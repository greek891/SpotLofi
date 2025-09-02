from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
import os

def apply_crt_green_effect(input_image, rgb_separation=False):
    if isinstance(input_image, str):
        image = Image.open(input_image)
    else:
        image = input_image
    
    image = image.resize((300, 300), Image.Resampling.LANCZOS)
    
    if rgb_separation:
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        img_array = np.array(image)
        height, width, channels = img_array.shape
        result = np.zeros_like(img_array)
        
        #### HORIZONTAL LINE EFFECT
        for y in range(height):
            stripe = y % 3  
            if stripe == 0:  ## RED
                result[y, :, 0] = img_array[y, :, 0]  
                result[y, :, 1] = img_array[y, :, 0] * 0.1  
                result[y, :, 2] = img_array[y, :, 0] * 0.1  
            elif stripe == 1:  ## GREEN
                result[y, :, 0] = img_array[y, :, 1] * 0.1 
                result[y, :, 1] = img_array[y, :, 1]  
                result[y, :, 2] = img_array[y, :, 1] * 0.1  
            else:  ## BLUE
                result[y, :, 0] = img_array[y, :, 2] * 0.1  
                result[y, :, 1] = img_array[y, :, 2] * 0.1  
                result[y, :, 2] = img_array[y, :, 2]
        
        image = Image.fromarray(result.astype(np.uint8))
        
        contrast_enhancer = ImageEnhance.Contrast(image)
        image = contrast_enhancer.enhance(1.2)
        
        color_enhancer = ImageEnhance.Color(image)
        image = color_enhancer.enhance(1.4)
        
        rgb_pixels = np.array(image)
        height, width = rgb_pixels.shape[:2]

        #### SCANLINES
        for y in range(0, height, 4):
            if y < height:
                rgb_pixels[y, :] = rgb_pixels[y, :] * 0.85
        
        crt_image = Image.fromarray(rgb_pixels)
        
    else:
        #### GREEN CRT
        gray_image = image.convert('L')
        contrast_enhancer = ImageEnhance.Contrast(gray_image)
        gray_image = contrast_enhancer.enhance(40)
        gray_image = gray_image.filter(ImageFilter.GaussianBlur(radius=1.5))
        gray_pixels = np.array(gray_image)

        black_color = np.array((15, 56, 15)) 
        secondary_color = np.array((155, 188, 15)) 

        height, width = gray_pixels.shape
        rgb_pixels = np.zeros((height, width, 3), dtype=np.uint8)
        normalized_gray = gray_pixels.astype(np.float32) / 255.0

        for i in range(3):
            rgb_pixels[:, :, i] = (
                black_color[i] * (1 - normalized_gray) + 
                secondary_color[i] * normalized_gray
            ).astype(np.uint8)

        for y in range(0, height, 2):
            if y < height:
                rgb_pixels[y, :] = rgb_pixels[y, :] * 0.7

        crt_image = Image.fromarray(rgb_pixels)

    background = Image.new('RGB', (320, 320), (36, 36, 36))
    background.paste(crt_image, (10, 10))
        
    return background

def apply_rgb_separation_effect(input_image):
  
    return apply_crt_green_effect(input_image, rgb_separation=True)

def process_image(input_path, output_path=None, rgb_mode=False):
 
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")
    
    if output_path is None:
        base_name = os.path.splitext(input_path)[0]
        suffix = "_rgb_crt" if rgb_mode else "_crt_green"
        output_path = f"{base_name}{suffix}.png"
    
    result_image = apply_crt_green_effect(input_path, rgb_separation=rgb_mode)
    result_image.save(output_path)
    return output_path

def main():
    import sys
    
    if len(sys.argv) < 2:
        return
    
    input_path = sys.argv[1]
    rgb_mode = "--rgb" in sys.argv
    
    try:
        output_path = process_image(input_path, rgb_mode=rgb_mode)
        print(f"CRT effect applied! Output saved to: {output_path}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()