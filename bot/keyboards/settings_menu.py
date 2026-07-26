from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton



def settings_menu(
    alerts,
    notifications,
    language="en"
):


    alert_status = (
        "🟢 ON"
        if alerts
        else
        "🔴 OFF"
    )


    notification_status = (
        "🟢 ON"
        if notifications
        else
        "🔴 OFF"
    )



    if language == "hy":

        alert_text = (
            f"🔔 Alert-ներ {alert_status}"
        )

        notification_text = (
            f"🔕 Ծանուցումներ {notification_status}"
        )

        back_text = (
            "⬅️ Հետ"
        )



    elif language == "ru":

        alert_text = (
            f"🔔 Алерты {alert_status}"
        )

        notification_text = (
            f"🔕 Уведомления {notification_status}"
        )

        back_text = (
            "⬅️ Назад"
        )



    else:

        alert_text = (
            f"🔔 Alerts {alert_status}"
        )

        notification_text = (
            f"🔕 Notifications {notification_status}"
        )

        back_text = (
            "⬅️ Back"
        )



    return InlineKeyboardMarkup(
        inline_keyboard=[

            [

                InlineKeyboardButton(
                    text=alert_text,
                    callback_data="toggle_alerts"
                )

            ],


            [

                InlineKeyboardButton(
                    text=notification_text,
                    callback_data="toggle_notifications"
                )

            ],


            [

                InlineKeyboardButton(
                    text=back_text,
                    callback_data="back_menu"
                )

            ]

        ]
    )