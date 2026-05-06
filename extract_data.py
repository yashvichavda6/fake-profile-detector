import instaloader

L = instaloader.Instaloader()

# Optional login (safe)
try:
    L.login("YOUR_USERNAME", "YOUR_PASSWORD")
except:
    print("Login skipped")


def get_profile_data(username):

    try:
        profile = instaloader.Profile.from_username(L.context, username)

        return {
            "profile_pic": 1,
            "nums/length username": sum(c.isdigit() for c in profile.username) / len(profile.username),
            "fullname words": len(profile.full_name.split()) if profile.full_name else 0,
            "nums/length fullname": sum(c.isdigit() for c in (profile.full_name or "")) / max(len(profile.full_name or ""), 1),
            "name==username": int(profile.full_name == profile.username),
            "description length": len(profile.biography or ""),
            "external url": int(profile.external_url is not None),
            "private": int(profile.is_private),
            "posts": profile.mediacount,
            "followers": profile.followers,
            "following": profile.followees
        }

    except Exception as e:
        print("Profile fetch error:", e)

        return {
            "profile_pic": 0,
            "nums/length username": 0,
            "fullname words": 0,
            "nums/length fullname": 0,
            "name==username": 0,
            "description length": 0,
            "external url": 0,
            "private": 1,
            "posts": 0,
            "followers": 0,
            "following": 0
        }