
'''
title = " hello ".strip()
valid = 1 <= len(title) <= 5
if valid:print("Ready")
else:print("Check title")



views = 25
if views == 25:label = "New"
elif views < 100:label = "Growing"
else:label = "Popular"
print(label)



signed_in = True
user_id = "user-a"
author_id = "user-b"
can_edit = signed_in and user_id == author_id
print(can_edit)
print(not signed_in)

'''
image_path = None
if image_path is None:
    print("No image")
title = "test"
if not title:
    print("Blank title")
print(image_path == title)