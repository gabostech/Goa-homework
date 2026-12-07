

# and - True იქნება მხოლოდ მაშინ როცა ორივე პირობა True არის
# or - True იქნება მაშინ როცა ერთ ერთი პირობა მაინც True არის
# not - მნიშვნელობას ცვლის საპირისპიროდ (True -> False False -> True)



# 100 > 50 -> True, რადგან 100 მეტია 50-ზე
# 50 != 50 -> False, რადგან 50 უდრის 50-ს
# გვაქვს: True and False
# and ოპერატორის დროს ორივე პირობა უნდა იყოს True
# ამიტომ საბოლოო შედეგი იქნება False

print(100 > 50 and 50 != 50)  # False



print(10 > 5)      # True
print(20 == 20)    # True
print(15 >= 10)    # True
print(7 < 3)       # False
print(12 != 12)    # False