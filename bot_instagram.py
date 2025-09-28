from instabot import Bot

my_bot = Bot()

# Login
my_bot.login(username="_axe_iam_ayat", password="ayat321")

# Follow user
my_bot.follow("iamsrk")

# Follow multiple users
my_bot.follow_users(["netflix", "marvel"])

# Unfollow non-followers
my_bot.unfollow_non_followers()

# Upload an image (make sure the image exists in the same directory)
# my_bot.upload_photo("example.jpg", caption="Hello from my bot!")

# Send message to someone (must provide username list)
my_bot.send_message("HI I am an AI bot", ["iamsrk"])

# Like user posts
my_bot.like_user("netflix", amount=5)

# Comment on last post of a user
user_id = my_bot.get_user_id_from_username("netflix")
media_ids = my_bot.get_user_medias(user_id, filtration=None)  # returns list of media
if media_ids:
    my_bot.comment(media_ids[0], "wow!")   # comment on the most recent post

# Get list of followers of anyone
followers_list = my_bot.get_user_followers("netflix")
following_list = my_bot.get_user_following("netflix")

# Print first 5 followers
for count, each_follower in enumerate(followers_list):
    if count > 4:
        break
    print(my_bot.get_username_from_user_id(each_follower))

# Print first 5 following
for count1, each_follow in enumerate(following_list):
    if count1 > 4:
        break
    print(my_bot.get_username_from_user_id(each_follow))

# Logout
my_bot.logout()
#cretor by Ayat Rahman