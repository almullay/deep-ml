def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    # d = {}
    # for v in values:
    #     if v in d:
    #         d[v]+=1
    #     else:
    #         d[v]=1
    # return max(d, key=d.get)
    return sum(values)/len(values)
