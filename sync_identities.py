import os
import json
import asyncio
from dotenv import load_dotenv
from azure.identity.aio import ClientSecretCredential
from msgraph import GraphServiceClient
from msgraph.generated.models.user import User
from msgraph.generated.models.password_profile import PasswordProfile

load_dotenv()

TENANT_ID = os.getenv("TENANT_ID")
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
DOMAIN = "woogwaysoutlook.onmicrosoft.com"

async def main():
    credential = ClientSecretCredential(tenant_id=TENANT_ID, client_id=CLIENT_ID, client_secret=CLIENT_SECRET)
    graph_client = GraphServiceClient(credential)
    try:
        with open("employees.json", "r") as file: employees = json.load(file)
    except FileNotFoundError:
        print("[ERROR] employees.json file not found."); await credential.close(); return

    for emp in employees:
        upn = f"{emp['first_name'].lower()}.{emp['last_name'].lower()}@{DOMAIN}"
        print(f"\nProcessing Identity Lifecycle for: {upn}")
        if emp["status"] == "Active":
            try:
                all_users = await graph_client.users.get()
                user_exists = False
                if all_users and all_users.value:
                    for u in all_users.value:
                        if u.employee_id == emp['employee_id']:
                            user_exists = True
                            break
                if user_exists:
                    print(f"--> [SKIPPED] User with Employee ID {emp['employee_id']} already exists.")
                    continue
                print(f"--> [JOINER] Provisioning account for {emp['first_name']} {emp['last_name']}...")
                password_profile = PasswordProfile(password="TempPassword123!", force_change_password_next_sign_in=True)
                new_user = User(account_enabled=True, display_name=f"{emp['first_name']} {emp['last_name']}", mail_nickname=f"{emp['first_name'].lower()}.{emp['last_name'].lower()}", user_principal_name=upn, job_title=emp["job_title"], department=emp["department"], employee_id=emp["employee_id"], password_profile=password_profile)
                created_user = await graph_client.users.post(new_user)
                print(f"--> [SUCCESS] Successfully provisioned User Object ID: {created_user.id}")
            except Exception as e: print(f"--> [ERROR] Failed to process active user: {e}")
        elif emp["status"] == "Terminated":
            try:
                all_users = await graph_client.users.get()
                target_user_id = None
                if all_users and all_users.value:
                    for u in all_users.value:
                        if u.user_principal_name and u.user_principal_name.lower() == upn.lower():
                            target_user_id = u.id
                            break
                if target_user_id:
                    await graph_client.users.by_user_id(target_user_id).patch(User(account_enabled=False))
                    print(f"--> [LEAVER] Account {upn} has been successfully DISABLED.")
                else: print(f"--> [SKIPPED] Leaver {upn} not found in directory.")
            except Exception as e: print(f"--> [ERROR] Failed to deprecate user access: {e}")
    await credential.close()

if __name__ == "__main__": asyncio.run(main())
