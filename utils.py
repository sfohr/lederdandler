import cv2, requests
from vinted import Item
import matplotlib.pyplot as plt
import numpy as np


def download_file(url: str, path: str) -> str:
    """
    Download file from url.

    Args:
        url (str): The url of the file.
        path (str): The path to save the file.

    Returns:
        file (str): The file.
    """
    #local_filename = url.split("/")[-1]
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        with open(path, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
    return path


def download_image_given_item(item: Item):
    """Downloads the image of the given item and saves it to the 'images' directory.

    Args:
        item (Item): The item whose image should be downloaded.

    """
    try:
        download_file(item.photo, f"images/{item.id}.jpeg")
    except:
        print(f"Error downloading image for item {item.id} with url {item.url}")

def plot_image_and_mask(
        image_path: str, 
        lower_hsv_color: np.array=np.array([160,50,50]), 
        upper_hsv_color: np.array=np.array([180,255,255])):
    """Plots the original image and the mask of the given image.
    
    Args:
        image_path (str): The path to the image.
        lower_hsv_color (np.array): The lower hsv color.
        upper_hsv_color (np.array): The upper hsv color.
    """
    img = cv2.imread(image_path)

    # convert to hsv
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # mask of e.g. red (160,50,50) ~ (180,255,255)
    mask = cv2.inRange(hsv, lower_hsv_color, upper_hsv_color)

    plt.figure(figsize=[10,10])
    plt.subplot(121);plt.imshow(img[:,:,::-1]);plt.title("Original",fontdict={'fontsize': 18});plt.axis('off');
    plt.subplot(122);plt.imshow(mask, cmap='gray');plt.title("Maskiert",fontdict={'fontsize': 18});plt.axis('off');

def save_mask_to_file(
    image_path: str, 
    file: str,
    lower_hsv_color: np.array=np.array([160,50,50]), 
    upper_hsv_color: np.array=np.array([180,255,255])
    ):
    """Saves the mask of the given image.

    Args:
        image_path (str): The path to the image.
        lower_hsv_color (np.array): The lower hsv color.
        upper_hsv_color (np.array): The upper hsv color.
        path (str): The path to save the mask.
    """
    img = cv2.imread(image_path)
    # convert to hsv
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # mask of e.g. red (160,50,50) ~ (180,255,255)
    mask = cv2.inRange(hsv, lower_hsv_color, upper_hsv_color)

    # save the mask to a file
    cv2.imwrite(file, mask)
