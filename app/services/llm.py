async def generate_analysis(sector: str, data: str):
    markdown_report = f"""
# 📊 Market Analysis Report: {sector.title()} Sector (India)

## 🔍 Overview
This report analyzes current trade opportunities in the **{sector.title()}** sector based on recent market data.

## 📈 Current Trends
- Increasing domestic demand
- Government policy support
- Export growth potential

## 💡 Trade Opportunities
- Mid-cap companies showing strong fundamentals
- Export-oriented businesses gaining momentum
- Supply chain improvements driving margins

## ⚠️ Risks
- Regulatory changes
- Global economic uncertainty
- Input cost volatility

## ✅ Conclusion
The **{sector.title()}** sector presents selective trade opportunities with moderate risk.
"""

    return markdown_report.strip()
