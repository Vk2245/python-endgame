def most_occured(s):
    words=s.split()
    ans=max(words, key=words.count)
    count= words.count(ans)
    return ans , count

