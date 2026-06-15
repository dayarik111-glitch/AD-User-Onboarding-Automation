
import pyad.aduser
import pyad.adcontainer
import pyad.adgroup
import time

# 1. SETTINGS
LANDING_OU = "OU=New-Hires,DC=LAB,DC=local"
FINAL_OU = "OU=Employees,DC=LAB,DC=local"
BASIC_GROUP = "Standard_Access"

def run_automation():
    print("--- Scanning New-Hires OU ---")
    try:
        # Load folders
        source = pyad.adcontainer.ADContainer.from_dn(LANDING_OU)
        dest = pyad.adcontainer.ADContainer.from_dn(FINAL_OU)
        
        for item in source.get_children():
            # Check if it is a user
            if item.type == "user":
                name = item.cn 
                print(f"User Detected: {name}")
                
                # 2. Add to Group
                group = pyad.adgroup.ADGroup.from_cn(BASIC_GROUP)
                group.add_members(item)
                print(f" - Successfully added to {BASIC_GROUP}")
                
                # THE MOVE (PowerShell Force)
                import subprocess
                print(f"Forcing move for {name}...")
                ps_cmd = f"Move-ADObject -Identity '{item.dn}' -TargetPath '{FINAL_OU}'"
                subprocess.run(["powershell", "-Command", ps_cmd])
                print(f" - SUCCESS: {name} is now in Employees.")

                
    except Exception as e:
        print(f"Status: {e}")

# Run the loop every 10 seconds
while True:
    run_automation()
    time.sleep(10)