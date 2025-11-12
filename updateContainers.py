import subprocess
import requests

def getContainerData():
     
    try:
        print("Using curl fallback")
        result = subprocess.run(
                #DEBUG: curl -s --unix-socket /run/podman/podman.sock http://d/v4.0.0/libpod/infolibpod/containers/json?all=true
                ["curl", "-s", "--unix-socket", "/run/podman/podman.sock", "http://d/v4.0.0/libpod/containers/json?all=true"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
        return result
    except Exception as e:
        print("Error executing curl command:", e)
        return None
    
def sendDataToDB(data):
    try:
        url = "http://conmon.its.albany.edu/add"
        # url = "http://127.0.0.1:5000/add"

        payload = f"-----011000010111000001101001\r\nContent-Disposition: form-data; name=\"data\"\r\n\r\n{data}\r\n-----011000010111000001101001--\r\n\r\n"
        headers = {"content-type": "multipart/form-data; boundary=---011000010111000001101001"}

        response = requests.post(url, data=payload, headers=headers, verify=False)

        print(response)

    except Exception as e:
        print("Failed to send data to remote DB:", e)

if __name__ == "__main__":
    result = getContainerData()
    if result.returncode == 0:
        container_data = result.stdout.decode('utf-8')
        sendDataToDB(container_data)
    else:
        print("Error retrieving container data:", result.stderr.decode('utf-8'))