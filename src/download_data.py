import requests

train_url = "https://raw.githubusercontent.com/PolyAI-LDN/task-specific-datasets/master/banking_data/train.csv"
test_url = "https://raw.githubusercontent.com/PolyAI-LDN/task-specific-datasets/master/banking_data/test.csv"

train_response = requests.get(train_url)
test_response = requests.get(test_url)

def download_dataset(url, file_path):
    try:
        response = requests.get(url,timeout=30)
        if response.status_code == 200:
            with open(file_path,"wb") as file:
                file.write(response.content)
            print(f"{file_path} downloaded successfully.")
        else:
            print(f"Download failed. Status code: {response.status_code}")
    except Exception as error:
        print(f"Download failed. {file_path}: {error}")

download_dataset(train_url, "data/raw/train.csv")
download_dataset(test_url, "data/raw/test.csv")
