import re

pattern = r"[A-Z] + lways"

text = '''"Forever & Always" is a song by the American singer-songwriter Taylor Swift (pictured) from her second studio album, Fearless (2008). Inspired by her 2008 relationship with Joe Jonas, the lyrics describe an abrupt breakup that leaves the narrator angered and confused. Produced by Swift and Nathan Chapman, "Forever & Always" is a country pop and pop rock song featuring guitars and fiddles. A "Piano Version" was released for the 2009 reissue Fearless: Platinum Edition. Critics highlighted Swift's emotional vocals, though some considered the song to be generic. It has been seen as a precursor for Swift's tendency to write songs inspired by her romantic relationships. "'''
matches = re.findall(pattern, text)
print(matches)
# for match in matches:
#     print(f"{match.span()[0]}:{match.span()[1]}")