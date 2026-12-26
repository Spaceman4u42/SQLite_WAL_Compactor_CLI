def main():
 import sqlite3,sys
 db=sys.argv.pop(1) if len(sys.argv)-1 else "knowledge.db"
 c=sqlite3.connect(db); c.execute("PRAGMA wal_checkpoint(TRUNCATE)"); c.execute("VACUUM")
if __name__=="__main__": main()
