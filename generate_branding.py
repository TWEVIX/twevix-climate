from PIL import Image, ImageDraw

def make_climate_assets():
    for filename, size in [("twevixclimate_logo.png", 512), ("favicon.png", 128)]:
        img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        pad = int(size * 0.06)
        draw.rounded_rectangle(
            [pad, pad, size - pad, size - pad],
            radius=int(size * 0.22),
            fill="#0B192C",
            outline="#0EA5E9",
            width=max(3, size // 48),
        )
        cx, cy = size // 2, size // 2
        r = int(size * 0.28)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline="#0EA5E9", width=max(4, size // 32))
        inner = int(r * 0.55)
        draw.polygon(
            [(cx, cy - inner), (cx + inner, cy), (cx, cy + inner), (cx - inner, cy)],
            fill="#10B981",
        )
        dot = int(r * 0.18)
        draw.ellipse([cx - dot, cy - dot, cx + dot, cy + dot], fill="#F8FAFC")
        img.save(filename)

if __name__ == "__main__":
    make_climate_assets()
