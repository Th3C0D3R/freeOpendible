# Unlock OpenAudible

### Place all files beside the `openaudible.jar`

## FIRST RUN:

#### create own public-private-key pair
```bash
python createKeyPair.py
```

#### Modify "name" and "email" in the licensePayload.json if you want:
```json 
{
  "license": "1234-5678-9ABC",  //<- ignore that, it will be replaced in the next step!
  "state": "valid",             //<- DO NOT CHANGE THAT!
  "source": "fastspring",       //<- DO NOT CHANGE THAT!
  "email": "FFA@piraacy.yeah",  
  "account_max": 99,            //<- DO NOT CHANGE THAT!
  "account_list": [],           //<- KEEP IT EMPTY GETS FILLED LATER!
  "expires":32503639427000,     //<- CAN CHANGE NEEDS TO BE IN THE FUTURE. MS SINCE EPOCH!
  "created": 946681201000,      //<- CAN CHANGE NEEDS TO BE IN THE PAST. MS SINCE EPOCH!
  "name":"Anonym"
}
```

#### Create valid license.json file based on the licensePayload.json:
```bash 
python sign_lic.py privkey.der "licensePayload.json" "data/settings/license.json"
```

#### make a backup of the "openaudible.jar"
```bash
copy openaudible.jar openaudible.backup.jar
```

#### replace public key with own public key
```bash
python injectKey.py openaudible.jar org/openaudible/license/keys/pubkey.der pubkey.der
```

#### replace public key with own public key
```bash
python removeFilesFromJar.py
```

#### create selfsignedCertificate (ONLY ONE-TIME) and give it a passphrase (REMEMBER IT FOR SIGNING)
```bash
keytool -genkeypair -alias selfSignedKey -keyalg EC -groupname secp384r1 -validity 3650 -keystore signing.p12 -storetype PKCS12
```

#### signing modified openAudible.jar (ENTER PASSPHRASE WHEN ASKED)
```bash
jarsigner -keystore signing.p12 -sigalg SHA384withECDSA -digestalg SHA-384 openaudible.jar selfSignedKey
``` 

#### run application with the original openaudible.bat
```bash
openaudible.bat
``` 
<br>

This is how the License Dialog should look like if everything worked:
![Valid](images/Unlocked.png)


# REPEATING STEPS FOR ADDING AUDIBLE ACCOUNTS:

- Connect your Audible account using the `Audible Account Manager` located at `File -> Manage Accounts...`
- [Follow prompt to connect]
- Successfull connected 

NOW IT ALREADY WORKS BUT YOU WILL ONLY GET AAX WITHOUT CONVERTING THEM TO MP3!

FOR MP3 CONVERTING YOU NEED TO DO THIS:
- Get your truncated User ID:
![Audible Account Manager](images/AAM.png)
- Add the UserID into the `licensePayload.json`:
```json 
{
  "license": "1234-5678-9ABC",  
  "state": "valid",             
  "source": "fastspring",       
  "email": "FFA@piraacy.yeah",  
  "account_max": 99,            
  "account_list": ["YOUR_USER_ID"],  //<= INCLUDE ANY USERID YOU NEED HERE AFTER CONNECTING!
  "expires": 32503639427000,     
  "created": 946681201000,      
  "name":"Anonym"
}
```
- rerun the license creation:
```bash 
python sign_lic.py privKey.der "licensePayload.json" "data/settings/license.json"
```
- YOU ARE DONE! CONGRATS!! IT SHOULD WORK NOW!
<br>
<br>

# Disclaimer

This project is intended for educational and research purposes only. It is provided to demonstrate technical concepts and promote a better understanding of software and its underlying mechanisms.

The author does not encourage or condone any illegal or unauthorized use of this project. Users are solely responsible for their actions and for ensuring compliance with applicable laws, regulations, and software license agreements.

The software is provided "AS IS", without warranty of any kind. The author assumes no liability for any damages or consequences arising from its use.
