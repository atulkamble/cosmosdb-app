```
Microsoft Cosmos DB 

1. Create CosmosDB 
2. Copy Connection string 
3. 

// on mac/linux

export CONFIGURATION__AZURECOSMOSDB__CONNECTIONSTRING='AccountEndpoint=https://mycosmosdb79770.documents.azure.com:443/;AccountKey=x0IoZXWlcMw91z7Epy3Zl1kuW9Mk7Sq3LrWrHxxPgK7dhP4XjwzFqcpPW7hmABEnoG7WsjOSzd3FACDbyapsag==;'

// on windows

$env:CONFIGURATION__AZURECOSMOSDB__CONNECTIONSTRING = 'AccountEndpoint=https://cosmosdb895656.documents.azure.com:443/;AccountKey=ReFHU84I35WutCcqaJ1LFjH4ERLOnwtgmSICMIYKoBvKIGnzcGqvtoXJ3xtY8y8TAC9zBBfB1KQgACDbu2G9OA==;'

Copy Connection String and Paste in line 25

4. Locally Run

// on mac

python --version
pip --version
pip install -r requirements.txt 
python app.py

// on windows

py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py


http://localhost:5000


```
