import os, json
print(json.dumps(dict(tool='SQLite_WAL_Compactor_CLI',load=os.getloadavg())))
