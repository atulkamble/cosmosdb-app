# Quickstart - Azure Cosmos DB for NoSQL - Python

Sample Python Flask web application using Azure Cosmos DB for NoSQL.

| Task | Link |
| --- | --- |
| Downloaded latest source code | <https://github.com/azurecosmosdb/quickstart-nosql-python/releases/latest/download/project.zip> |
| Open in GitHub Codespaces | <https://codespaces.new/AzureCosmosDB/quickstart-nosql-python?template=true&quickstart=1> |

## Run this

1. Set the Cosmos DB connection string through an environment variable:

   ```shell
   export CONFIGURATION__AZURECOSMOSDB__CONNECTIONSTRING="AccountEndpoint=...;"
   ```

1. Start the application:

    ```shell
    pip install -r requirements.txt
    python app.py
    ```
