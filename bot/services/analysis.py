def analyze_coin(change=None):

    if change is None:
        return (
            "❓ No market data available"
        )


    if change >= 5:

        return (
            "🔥 Strong Momentum\n"
            "Price is moving up strongly.\n"
            "Short-term trend looks positive."
        )


    elif change > 0:

        return (
            "📈 Positive Trend\n"
            "Coin is growing slowly.\n"
            "Market sentiment is positive."
        )


    elif change <= -5:

        return (
            "🔻 Weak Momentum\n"
            "Price dropped significantly.\n"
            "High volatility detected."
        )


    else:

        return (
            "➖ Neutral Trend\n"
            "No strong movement detected."
        )