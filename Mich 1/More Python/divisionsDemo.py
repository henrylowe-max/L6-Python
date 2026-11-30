def divisions(a,b):
    ok = False
    
    try:
        remainder = a / b
    except ZeroDivisionError as e:
        print(f"Division by zero (b is 0)! \nError! {e}")
    except Exception as e:
        print(f"Exception caught! \nError! {e}")
    else:
        ok = True
    finally:
        if ok:
            return (a/b,a//b,a%b)
        else:
            return None
    
    if not ok:
        return a/b
    
def main():
    a = 100
    b = 0
    print(f" divisions({a}/{b}) = {divisions(a,b)}")

main()