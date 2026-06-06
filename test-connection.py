import rebalancer as u

conn = u.EtradeConnection('config.ini', 'screen')

accounts = conn.list_accounts()
print("Accounts found:")
for a in accounts:
    print(a)