#you can now use multiple context managers in a
# single "with" statement more cleanly using the
# parenthesis context manager.
 
with (
    open('01_walrus.py') as f1,
    open('02_type.py') as f2
):