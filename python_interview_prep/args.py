#*args The allows a function to accept any number of positional arguments.
#Python collects those arguments into a tuple.
def stu(*args):
    print(args)
stu(12,"am",2423)