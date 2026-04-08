def specail_for(iterable):
    iterator=iter(iterable)
    while True:
        try :
            print(iterator)
            print(next(iterator))
        except StopIteration:
            break
specail_for([1,2,3,4])
