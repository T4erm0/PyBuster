import requests
print("Welcome To PyBuster")

#Getting User Preferences
input_url = input("Please enter your url: ")

file = open("common.txt", "r")
for line in file:
    test_url = input_url + line.strip()
    result = requests.get(test_url)

    print("Starting Scan...")

    if result.status_code == 200:
        print(str(result.status_code) + " " + input_url + line + " Found!")