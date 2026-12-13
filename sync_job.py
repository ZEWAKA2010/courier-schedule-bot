import asyncio
import json
import os
from datetime import datetime
from pathlib import Path
from aiogram import Bot

BOT_TOKEN = os.environ["BOT_TOKEN"]
ADMIN_CHAT_ID = int(os.environ["ADMIN_CHAT_ID"])
DATA_FILE = Path("schedule_data.json")


def load_data() -> dict:
    if not DATA_FILE.exists():
        return {"items": []}
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_data(data: dict) -> None:
    DATA_FILE.write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def order_sort_key(item: dict):
    t = item.get("sort_time", "99:99")
    try:
        return (0, datetime.strptime(t, "%H:%M"))
    except ValueError:
        return (1, t)


def format_new_order_alert(item: dict) -> str:
    products = item.get("products") or []
    products_str = "\n".join(f"• {p}" for p in products) or "• —"
    return (
        f"🔔 Новый заказ #{item.get('order_id')} встроен в расписание!\n\n"
        f"⏰ Время: {item.get('time')} ({item.get('date')})\n"
        f"🚇 Метро: {item.get('metro')}\n"
        f"🚚 Способ: {item.get('delivery_type')}\n"
        f"💰 Итого: {item.get('total')} (Курьеру: {item.get('courier_pay')})\n"
        f"💬 Комментарий: {item.get('comment')}\n"
        f"👤 Клиент: {item.get('username')} (ID: {item.get('user_id')})\n\n"
        f"📦 Товары:\n{products_str}"
    )


async def run_sync() -> None:
    data = load_data()
    items = data.get("items", [])

    newly_added = [item for item in items if not item.get("integrated")]
    for item in newly_added:
        item["integrated"] = True

    items.sort(key=order_sort_key)
    data["items"] = items
    save_data(data)

    if newly_added:
        bot = Bot(token=BOT_TOKEN)
        try:
            for order in newly_added:
                await bot.send_message(
                    chat_id=ADMIN_CHAT_ID,
                    text=format_new_order_alert(order),
                )
        finally:
            await bot.session.close()


if __name__ == "__main__":
    asyncio.run(run_sync())