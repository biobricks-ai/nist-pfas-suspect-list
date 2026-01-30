import requests
import os

def download_file():
    url = "https://data.nist.gov/od/ds/ark:/88434/mds2-2387/PFAS%20Suspect%20List.xlsx"
    local_filename = "download/PFAS_Suspect_List.xlsx"
    
    print(f"Downloading {url} to {local_filename}...")
    
    # Use a session with headers to mimic a browser if necessary, though NIST is usually open
    session = requests.Session()
    response = session.get(url, stream=True)
    response.raise_for_status()
    
    with open(local_filename, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    
    print("Download complete.")

if __name__ == "__main__":
    os.makedirs("download", exist_ok=True)
    download_file()
