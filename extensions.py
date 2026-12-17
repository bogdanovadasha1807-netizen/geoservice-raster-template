import numpy as np
from scipy.ndimage import label

NAME = "Анализ водных объектов"

def extension(maps, card, result):
    water_id = card["classes"].index("вода")
    pixel_km2 = result["pixel_km2"]
    table = []

    for period in sorted(maps, key=str):
        m = maps[period]
        inside = m >= 0
        water = m == water_id

        objects, count = label(
            water, structure=np.ones((3, 3))
        )

        areas = np.bincount(
            objects.ravel()
        )[1:] * pixel_km2

        total = float(areas.sum())
        mean = float(areas.mean()) if count else 0
        maximum = float(areas.max()) if count else 0
        share = float(water.sum() / inside.sum() * 100) if inside.any() else 0

        table.append({
            "Период": str(period),
            "Количество объектов": int(count),
            "Общая площадь, км²": round(total, 3),
            "Средняя площадь, км²": round(mean, 3),
            "Максимальная площадь, км²": round(maximum, 3),
            "Доля воды, %": round(share, 2)
        })

    text = "Водные объекты выделены по связным пикселям класса «вода»."

    if table:
        last = table[-1]
        text = (
            f"Выявлено водных объектов: "
            f"{last['Количество объектов']}. "
            f"Общая площадь: "
            f"{last['Общая площадь, км²']} км². "
            f"Доля воды: {last['Доля воды, %']}%."
        )

    return {"name": NAME, "table": table, "text": text}
