import oracledb


# Database connection
def get_connection():
    try:
        conn = oracledb.connect("system/password@localhost/orcl")

        return conn
    except Exception as e:
        print("Database connection error:", e)
        return None


# 1. Open an account
def open_account(acno, cname, bal, pin, bname):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO Banking VALUES (:1, :2, :3, :4, :5)",
                    (acno, cname, bal, pin, bname))
        conn.commit()
        print("✅ Account created successfully.")
    except Exception as e:
        print("❌ Error creating account:", e)
    finally:
        cur.close()
        conn.close()


# 2. Generate or change PIN
def pin_generate(acno, new_pin):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("UPDATE Banking SET PIN = :1 WHERE ACNO = :2",
                    (new_pin, acno))
        if cur.rowcount == 0:
            print("❌ Account not found.")
        else:
            conn.commit()
            print("✅ PIN generated/updated successfully.")
    except Exception as e:
        print("❌ Error updating PIN:", e)
    finally:
        cur.close()
        conn.close()


# 3. Deposit
def deposit(acno, amount):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("UPDATE Banking SET BAL = BAL + :1 WHERE ACNO = :2",
                    (amount, acno))
        if cur.rowcount == 0:
            print("❌ Account not found.")
        else:
            conn.commit()
            print("✅ Deposit successful.")
    except Exception as e:
        print("❌ Error during deposit:", e)
    finally:
        cur.close()
        conn.close()


# 4. Withdraw
def withdraw(acno, amount):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("SELECT BAL FROM Banking WHERE ACNO = :1", (acno,))
        row = cur.fetchone()
        if not row:
            print("❌ Account not found.")
            return
        if row[0] < amount:
            print("❌ Insufficient funds.")
            return
        cur.execute("UPDATE Banking SET BAL = BAL - :1 WHERE ACNO = :2",
                    (amount, acno))
        conn.commit()
        print("✅ Withdrawal successful.")
    except Exception as e:
        print("❌ Error during withdrawal:", e)
    finally:
        cur.close()
        conn.close()


# 5. Search for a customer
def search_customer(acno):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("SELECT * FROM Banking WHERE ACNO = :1", (acno,))
        row = cur.fetchone()
        if row:
            print(f"\nAccount No: {row[0]}\nName: {row[1]}\nBalance: {row[2]}\nPIN: {row[3]}\nBranch: {row[4]}\n")
        else:
            print("❌ Account not found.")
    except Exception as e:
        print("❌ Error searching account:", e)
    finally:
        cur.close()
        conn.close()


# 6. View single customer
def view_customer(acno):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("SELECT * FROM Banking WHERE ACNO = :1", (acno,))
        row = cur.fetchone()
        if row:
            print(f"{row[0]:<10}{row[1]:<20}{row[2]:<10}{row[3]:<10}{row[4]:<15}")
        else:
            print("❌ Account not found.")
    finally:
        cur.close()
        conn.close()


# 7. View all customers
def view_customers():
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("SELECT * FROM Banking ORDER BY ACNO")
        print(f"{'ACNO':<10}{'NAME':<20}{'BALANCE':<10}{'PIN':<10}{'BRANCH':<15}")
        print("-" * 65)
        for row in cur:
            print(f"{row[0]:<10}{row[1]:<20}{row[2]:<10}{row[3]:<10}{row[4]:<15}")
    finally:
        cur.close()
        conn.close()


# 8. Close account
def close_account(acno):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM Banking WHERE ACNO = :1", (acno,))
        if cur.rowcount == 0:
            print("❌ Account not found.")
        else:
            conn.commit()
            print("✅ Account closed successfully.")
    except Exception as e:
        print("❌ Error closing account:", e)
    finally:
        cur.close()
        conn.close()