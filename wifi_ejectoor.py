import subprocess

def get_saved_wifi_passwords():
    try:
        # Get all saved Wi-Fi profiles
        profiles_data = subprocess.check_output(["netsh", "wlan", "show", "profiles"]).decode("utf-8").split("\n")
        profiles = [line.split(":")[1].strip() for line in profiles_data if "All User Profile" in line]

        print("{:<30}|  {:<}".format("Wi-Fi Name", "Password"))
        print("-" * 50)

        for profile in profiles:
            try:
                # Get the Wi-Fi password from each profile
                result = subprocess.check_output(["netsh", "wlan", "show", "profile", profile, "key=clear"]).decode("utf-8").split("\n")
                password_lines = [line.split(":")[1].strip() for line in result if "Key Content" in line]
                password = password_lines[0] if password_lines else "N/A"
            except subprocess.CalledProcessError:
                password = "Error reading"

            print("{:<30}|  {:<}".format(profile, password))
    except Exception as e:
        print("Error:", str(e))

get_saved_wifi_passwords()