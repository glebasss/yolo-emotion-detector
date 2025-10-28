from Api_key import API_KEY
API_KEY = API_KEY
MODEL_PATH = r"runs/detect/train/weights/best.pt"
emoji_to_path = {
    "Anticipate": "imgs/Anticipation.png",
    "Kiss": "imgs/Kiss.png",
    "Laugh": "imgs/Laugh.png",
    "Sigma": "imgs/sigma.png",
    "Sleep": "imgs/Sleepy.png",
    "Tongue": "imgs/Tongue.png",
}
emoji_resolution = {
    'x': 512,
    'y': 512,
}
