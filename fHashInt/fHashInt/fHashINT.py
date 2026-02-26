from pathlib import Path
import hashlib
import datetime

dir_path = Path("/home/csusb/Downloads/fHashInt")

def logHashes(dir_path):
    try:
        # get file from a directory
        files = [f for f in dir_path.glob("*.*") if f.is_file()]
        for file_path in files:
            # get sha-256 hash of the file
            with open(dir_path / file_path, 'rb') as f:
                file_hash = hashlib.sha256(f.read()).hexdigest()
            # add to log: filename, hash, time hashed
            time = datetime.datetime.now()
            entry = "Name: " + f.name + " File-hash: " + file_hash + " Time-Hashed: " + str(time) + "\n"
            with open('log.txt','a') as log_file:
                log_file.write(entry)
        print("Hashes Successfully logged")
    except Exception as e:
        print("Error: Could not log hashes" + str(e))

def checkHash():
    fileName = input("Enter the filename: ")
    hash = input("Enter your hash: ")
    with open('log.txt','r') as f:
        for line in f.readlines():
            if fileName in line:
                print("File found")
                parts = line.split()
                loghash = parts[3]
                if hash == loghash:
                    print("Hash matches, file unchanged")
                else:
                    print("Hash does not match, file is changed")

def compareLogs():
    print("comparing logs: \n")
    with open('log.txt','r') as f1, open('log2.txt','r') as f2:
        lines1 = f1.readlines()
        lines2 = f2.readlines()
        log1Hashes = {}
        for line1 in lines1:
            parts1 = line1.split()
            timestamp1 = parts1[0] + parts1[1]
            hash1 = parts1[3]
            log1Hashes[hash1] = timestamp1
        
        log2Hashes = {}
        for line2 in lines2:
            parts2 = line2.split()
            timestamp2 = parts2[0] + parts2[1]
            hash2 = parts2[3]
            log2Hashes[hash2] = timestamp2
        
        # sets
        common = set(log1Hashes) & set(log2Hashes)
        onlyLog1 = set(log1Hashes) - set(log2Hashes)
        onlyLog2 = set(log2Hashes) - set(log1Hashes)
        # logic
        for hash in common:
            print(log1Hashes[hash] + ' same hash')
        for hash in onlyLog1:
            print(log1Hashes[hash] + ' modified or deleted')
        for hash in onlyLog2:
            print(log2Hashes[hash] + ' added')

def main():
    logHashes(dir_path)
    #checkHash()
    compareLogs()

main()