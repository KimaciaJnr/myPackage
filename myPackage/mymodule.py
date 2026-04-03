def top_n (items, n):
    """Return thte top n items inan array, in desc order
    
     Args:
        items (array): list or array-like object
        n (int): num of items to return


    Return:
        array: top n items, in desc order

    Example: 
        >>> top_n([8,3,2,7,4], 3)
        [8,7,3]
    """
    for i in range(n): #sort untill we have top n items
        for j in range(len(items)-1-i):

            if items[j] > items[j+1]: # if this item is bigger than the next ietm
                items[j], items[j+1] = items[j+1], items[j]
    
    #get last 2 items
    top_n = items[-n:]

    # return in desc order
    return top_n[::-1]