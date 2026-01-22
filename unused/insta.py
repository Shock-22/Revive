import instaloader
import json
import os

def get_insta(profile='weatherindia'):
    L = instaloader.Instaloader()
    #enter profile name here
    print(f'ACCESSING SOCIAL OF SOURCE : {profile}')
    profile_name = profile
    profile = instaloader.Profile.from_username(L.context, profile_name)

    post_count = 0
    posts_data = []

    if not os.path.exists('data/images'):
        os.makedirs('data/images')
    
    print('SHELLING TO GRAPHSIDECAR ')
    for post in profile.get_posts():
        if post.is_pinned:
            continue

        if post.typename == "GraphSidecar":
            for i, sidecar_node in enumerate(post.get_sidecar_nodes()):
                img_url = sidecar_node.display_url
                img_filename = f"data/images/{profile_name}post{post_count + 1}img{i + 1}.jpg"
                L.download_pic(img_filename, img_url, post.date_utc)
        else:
            img_url = post.url
            img_filename = f"data/images/{profile_name}post{post_count + 1}_img_1.jpg"
            L.download_pic(img_filename, img_url, post.date_utc)

        post_data = {
            "post_number": post_count + 1,
            "timestamp": post.date_utc.isoformat(),
            "text": post.caption or ""
        }
        posts_data.append(post_data)
        post_count += 1
        print(f'---> ACCESS GRANTED TO POST {post_count}')
        if post_count >= 5:
            break

    json_filename = f"data/images/{profile_name}_posts_data.json"
    with open(json_filename, 'w') as json_file:
        json.dump(posts_data, json_file, indent=4)

    print(f"Downloaded {post_count} posts and saved captions to {json_filename}")




def get_insta_login(profile='weatherindia'):
    L = instaloader.Instaloader()
    L.context._session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
})

    profile_name = profile

    # Use a session file to avoid repeated logins
    SESSION_FILE = f"{profile}_session"

    try:
        # Load session if available
        L.load_session_from_file('vishaal_testing', SESSION_FILE)
        print("Session loaded successfully.")
    except FileNotFoundError:
        print("Session file not found. Logging in...")
        # Login credentials
        USERNAME = 'vishaal_67'
        PASSWORD = 'svishaal_123'

        try:
            L.login(USERNAME, PASSWORD)
            # Save the session for future use
            L.save_session_to_file(SESSION_FILE)
            print("Session saved successfully.")
        except instaloader.exceptions.ConnectionException as e:
            print("Login failed:", e)
            return
        except instaloader.exceptions.LoginException as e:
            print(f"Login failed: {e}")
            return

    # Access the profile
    print(f'ACCESSING SOCIAL OF SOURCE: {profile}')
    profile = instaloader.Profile.from_username(L.context, profile)

    post_count = 0
    posts_data = []

    # Ensure the directory exists
    if not os.path.exists('data/images'):
        os.makedirs('data/images')

    print('SHELLING TO GRAPHSIDECAR...')
    for post in profile.get_posts():
        if post.is_pinned:
            continue

        if post.typename == "GraphSidecar":
            for i, sidecar_node in enumerate(post.get_sidecar_nodes()):
                img_url = sidecar_node.display_url
                img_filename = f"data/images/{profile_name}post{post_count + 1}img{i + 1}.jpg"
                L.download_pic(img_filename, img_url, post.date_utc)
        else:
            img_url = post.url
            img_filename = f"data/images/{profile_name}post{post_count + 1}_img_1.jpg"
            L.download_pic(img_filename, img_url, post.date_utc)

        post_data = {
            "post_number": post_count + 1,
            "timestamp": post.date_utc.isoformat(),
            "text": post.caption or ""
        }
        posts_data.append(post_data)
        post_count += 1
        print(f'---> ACCESS GRANTED TO POST {post_count}')
        if post_count >= 5:
            break

    json_filename = f"data/images/{profile_name}_posts_data.json"
    with open(json_filename, 'w') as json_file:
        json.dump(posts_data, json_file, indent=4)

    print(f"Downloaded {post_count} posts and saved captions to {json_filename}")
    return posts_data


get_insta_login()