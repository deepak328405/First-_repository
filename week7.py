#Q1
"""class book:
 copies =0
 def addbook(self):
  book.copies+=1
 def soldbook(self):
  book.copies-=1
obj1=book()
obj1.addbook()
print(obj1.copies)
obj1.soldbook()
print(obj1.copies)"""
#Q2
class Time:
    def __init__(self, hours=0, minutes=0):
        self.hours = hours
        self.minutes = minutes

    def add_time(self, other):
        total_minutes = self.minutes + other.minutes
        total_hours = self.hours + other.hours + total_minutes // 60
        self.hours = total_hours
        self.minutes = total_minutes % 60

    def __str__(self):
                return f"{self.hours} hour(s) and {self.minutes} minute(s)"

class BreadTime:
    def __init__(self, current_time, bread_time):
        self.current_time = current_time
        self.bread_time = bread_time

    def bread_done_time(self):
        done_time = Time(self.current_time.hours, self.current_time.minutes)
        done_time.add_time(self.bread_time)
        return done_time

current_time = Time(2, 41)  
bread_time = Time(2, 45)
bread_maker = BreadTime(current_time, bread_time)

done_time = bread_maker.bread_done_time()
print(f"Current Time: {current_time}")
print(f"Bread Baking Time: {bread_time}")
print(f"Bread will be done at: {done_time}")








# Q3
class Palindrome:
    def reverse(self, s: str) -> str:
        return s[::-1]
def isPalindrome(self, s: str) -> bool:
        return s == self.reverse(s)
if __name__ == "__main__":
    shop = Bookshop()
    shop.add_book("Python 101", 10)
    shop.sell_book("Python 101", 3)
    print("Bookshop Inventory:", shop.get_inventory())
    current_time = Time(2, 30)  
    bread_time = Time(1, 20)
    bread_maker = BreadTime(current_time, bread_time)
    print("Bread will be done at:", bread_maker.bread_done_time())
    p = Palindrome()
    test_str = "racecar"
    print(f"Reverse of '{test_str}':", p.reverse(test_str))
    print(f"Is '{test_str}' a palindrome?:", p.isPalindrome(test_str))
