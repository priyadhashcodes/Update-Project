from PIL import Image, ImageDraw, ImageFont
import qrcode

# ✅ Load Background Image
background_path = r"C:\Users\Priya\PycharmProjects\PythonProject3\kp.jpg"
banner = Image.open(background_path).convert("RGBA")
banner = banner.resize((1080, 1350))

# ✅ Add Gradient Overlay (Top-dark to bottom-light)
gradient = Image.new('RGBA', banner.size, (0, 0, 0, 0))
for y in range(banner.height):
    alpha = int(180 * (1 - y / banner.height))
    for x in range(banner.width):
        gradient.putpixel((x, y), (0, 0, 0, alpha))
banner = Image.alpha_composite(banner, gradient)

# ✅ Drawing Setup
draw = ImageDraw.Draw(banner)
center_x = banner.width // 2

# ✅ Fonts
font_path_bold = "arialbd.ttf"
font_path_regular = "arial.ttf"
font_path_script = "ariali.ttf"

title_font     = ImageFont.truetype(font_path_bold, 120)
quote_font     = ImageFont.truetype(font_path_script, 70)
highlight_font = ImageFont.truetype(font_path_bold, 65)
address_font   = ImageFont.truetype(font_path_regular, 45)

# ✅ Colors
color_red    = (178, 34, 34)
color_green  = (60, 179, 113)
color_yellow = (255, 215, 0)
orange_shades = [(255, 140, 0), (255, 165, 0), (255, 200, 0)]

# ✅ Centered Text with Shadow
def draw_centered_text(text, y, font, fill, shadow_color=(0, 0, 0), offset=2):
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    x = center_x - text_width // 2
    draw.text((x + offset, y + offset), text, font=font, fill=shadow_color)
    draw.text((x, y), text, font=font, fill=fill)

# ✅ Main Title & Tagline
draw_centered_text("BALAJI STORES", 74, title_font, color_red)
draw_centered_text("“Trusted by families, loved by locals”", 300, quote_font, color_green)
draw_centered_text("Visit BALAJI STORES Today!", 400, quote_font, color_yellow)

'''# ✅ Gradient Address Block
address_text = "Teachers Colony, HSR Layout,\nBengaluru\nKoramangala - 560034"
address_colors = [(255, 140, 0), (255, 165, 0), (255, 215, 0)]'''

def draw_gradient_address(text, position, font, colors, spacing=50):
    lines = text.split('\n')
    x, y = position
    for i, line in enumerate(lines):
        draw.text((x, y + i * spacing), line, font=font, fill=colors[i % len(colors)])

# Optional Highlight Box Behind Address
#draw.rounded_rectangle([(40, 1120), (580, 1300)], radius=20, fill=(255, 248, 220, 255))
#draw_gradient_address(address_text, (60, 1140), address_font, address_colors)

# ✅ QR Code Generator
qr_data = "https://goo.gl/maps"  # Update with actual location link
qr = qrcode.QRCode(box_size=8, border=2)
qr.add_data(qr_data)
qr.make(fit=True)
qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGBA")
qr_img = qr_img.resize((180, 180))

# White Border Around QR
border_size = 4
qr_with_border = Image.new("RGBA", (qr_img.width + 2 * border_size, qr_img.height + 2 * border_size), (255, 255, 255, 255))
qr_with_border.paste(qr_img, (border_size, border_size), qr_img)

# ✅ Paste QR Bottom Right
qr_x = banner.width - qr_with_border.width - 50
qr_y = banner.height - qr_with_border.height - 50
banner.paste(qr_with_border, (qr_x, qr_y), qr_with_border)

# ✅ Save Final Banner
output_path = r"C:\Users\Priya\PycharmProjects\PythonProject3\balaji_banner_final.png"
banner.save(output_path)
print(f"✅ Final banner saved at {output_path}")
