#scenario:
#marks should be between 0 -100
#negative marks are invalid
#Marks greater than 100 are invalid
#1.create your own class of exception
#2.Inherit parent class-exception


class InvalidMarkError(Exception):
    pass
def validate_marks(marks):
    if marks<0 or marks>100:
        raise InvalidMarkError("marks should be between 0 -100")
    print("valid marks")

try:
   validate_marks(-20)
   #validate_marks(50)
   #validate_marks(102)
except InvalidMarkError as e:
    print("something went wrong!",e)