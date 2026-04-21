import random
import math

random.seed(42)

MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

_COMPANIES_BASE = [
    {
        'name': 'Apple Inc.', 'ticker': 'AAPL', 'sector': 'Technology',
        'base_price': 175.0, 'logo_bg': '#1c1c1e', 'logo_color': '#f5f5f7',
        'description': 'Designs and markets smartphones, computers, tablets, and wearables.',
        'market_cap': '2.71T', 'pe_ratio': 28.5, 'beta': 1.24, 'dividend': 0.58,
        'volatility': 0.04,
        'products': [
            {'name': 'iPhone', 'pct': 52}, {'name': 'Services', 'pct': 22},
            {'name': 'Mac', 'pct': 8}, {'name': 'iPad', 'pct': 8}, {'name': 'Wearables', 'pct': 10}
        ]
    },
    {
        'name': 'Microsoft Corp.', 'ticker': 'MSFT', 'sector': 'Technology',
        'base_price': 380.0, 'logo_bg': '#00a4ef', 'logo_color': '#ffffff',
        'description': 'Develops cloud solutions, software, and enterprise services.',
        'market_cap': '2.83T', 'pe_ratio': 35.2, 'beta': 0.90, 'dividend': 0.75,
        'volatility': 0.035,
        'products': [
            {'name': 'Cloud (Azure)', 'pct': 43}, {'name': 'Productivity', 'pct': 33},
            {'name': 'Personal Computing', 'pct': 24}
        ]
    },
    {
        'name': 'Alphabet Inc.', 'ticker': 'GOOGL', 'sector': 'Technology',
        'base_price': 141.0, 'logo_bg': '#4285f4', 'logo_color': '#ffffff',
        'description': 'Parent of Google, operating in search, advertising and cloud.',
        'market_cap': '1.76T', 'pe_ratio': 25.8, 'beta': 1.06, 'dividend': 0.0,
        'volatility': 0.042,
        'products': [
            {'name': 'Google Search', 'pct': 57}, {'name': 'YouTube Ads', 'pct': 11},
            {'name': 'Google Cloud', 'pct': 11}, {'name': 'Other Google', 'pct': 17},
            {'name': 'Other Bets', 'pct': 4}
        ]
    },
    {
        'name': 'NVIDIA Corp.', 'ticker': 'NVDA', 'sector': 'Technology',
        'base_price': 495.0, 'logo_bg': '#76b900', 'logo_color': '#ffffff',
        'description': 'Designs GPUs for gaming, data centers, and AI applications.',
        'market_cap': '1.22T', 'pe_ratio': 65.4, 'beta': 1.68, 'dividend': 0.16,
        'volatility': 0.07,
        'products': [
            {'name': 'Data Center', 'pct': 55}, {'name': 'Gaming', 'pct': 27},
            {'name': 'Professional Viz', 'pct': 8}, {'name': 'Automotive', 'pct': 5},
            {'name': 'OEM & Other', 'pct': 5}
        ]
    },
    {
        'name': 'Amazon.com Inc.', 'ticker': 'AMZN', 'sector': 'Consumer Discretionary',
        'base_price': 178.0, 'logo_bg': '#ff9900', 'logo_color': '#232f3e',
        'description': 'Online retail, cloud computing, digital streaming and AI.',
        'market_cap': '1.85T', 'pe_ratio': 60.2, 'beta': 1.15, 'dividend': 0.0,
        'volatility': 0.05,
        'products': [
            {'name': 'AWS', 'pct': 16}, {'name': 'Online Stores', 'pct': 38},
            {'name': 'Third-Party', 'pct': 23}, {'name': 'Advertising', 'pct': 9},
            {'name': 'Prime & Other', 'pct': 14}
        ]
    },
    {
        'name': 'Meta Platforms', 'ticker': 'META', 'sector': 'Technology',
        'base_price': 485.0, 'logo_bg': '#0668E1', 'logo_color': '#ffffff',
        'description': 'Social media platforms and metaverse technologies.',
        'market_cap': '1.24T', 'pe_ratio': 33.4, 'beta': 1.22, 'dividend': 0.0,
        'volatility': 0.055,
        'products': [
            {'name': 'Facebook', 'pct': 35}, {'name': 'Instagram', 'pct': 32},
            {'name': 'WhatsApp', 'pct': 15}, {'name': 'Messenger', 'pct': 10},
            {'name': 'Reality Labs', 'pct': 8}
        ]
    },
    {
        'name': 'Tesla Inc.', 'ticker': 'TSLA', 'sector': 'Automotive',
        'base_price': 200.0, 'logo_bg': '#cc0000', 'logo_color': '#ffffff',
        'description': 'Electric vehicles, energy storage, and solar products.',
        'market_cap': '636.2B', 'pe_ratio': 52.1, 'beta': 2.01, 'dividend': 0.0,
        'volatility': 0.08,
        'products': [
            {'name': 'Model 3/Y', 'pct': 55}, {'name': 'Model S/X', 'pct': 15},
            {'name': 'Energy Gen.', 'pct': 10}, {'name': 'Services', 'pct': 12},
            {'name': 'Other', 'pct': 8}
        ]
    },
    {
        'name': 'JPMorgan Chase', 'ticker': 'JPM', 'sector': 'Financials',
        'base_price': 195.0, 'logo_bg': '#1a3a6b', 'logo_color': '#ffffff',
        'description': 'Global financial services, banking and investment.',
        'market_cap': '562.3B', 'pe_ratio': 11.8, 'beta': 1.12, 'dividend': 4.0,
        'volatility': 0.038,
        'products': [
            {'name': 'Consumer Banking', 'pct': 38}, {'name': 'Investment Bank', 'pct': 32},
            {'name': 'Commercial Bank', 'pct': 18}, {'name': 'Asset Management', 'pct': 12}
        ]
    },
    {
        'name': 'Visa Inc.', 'ticker': 'V', 'sector': 'Financials',
        'base_price': 275.0, 'logo_bg': '#1a1f71', 'logo_color': '#f7b731',
        'description': 'Global payments technology connecting consumers and businesses.',
        'market_cap': '564.8B', 'pe_ratio': 29.6, 'beta': 0.94, 'dividend': 1.80,
        'volatility': 0.032,
        'products': [
            {'name': 'Data Processing', 'pct': 40}, {'name': 'Service Revenue', 'pct': 33},
            {'name': 'International', 'pct': 22}, {'name': 'Other', 'pct': 5}
        ]
    },
    {
        'name': 'Johnson & Johnson', 'ticker': 'JNJ', 'sector': 'Healthcare',
        'base_price': 155.0, 'logo_bg': '#d0021b', 'logo_color': '#ffffff',
        'description': 'Pharmaceutical, medical device, and consumer health products.',
        'market_cap': '374.2B', 'pe_ratio': 16.2, 'beta': 0.55, 'dividend': 4.76,
        'volatility': 0.028,
        'products': [
            {'name': 'Innovative Medicine', 'pct': 55}, {'name': 'MedTech', 'pct': 35},
            {'name': 'Consumer Health', 'pct': 10}
        ]
    },
    {
        'name': 'Pfizer Inc.', 'ticker': 'PFE', 'sector': 'Healthcare',
        'base_price': 28.0, 'logo_bg': '#003399', 'logo_color': '#ffffff',
        'description': 'Biopharmaceutical company developing vaccines and medicines.',
        'market_cap': '158.4B', 'pe_ratio': 9.2, 'beta': 0.63, 'dividend': 6.40,
        'volatility': 0.035,
        'products': [
            {'name': 'Oncology', 'pct': 22}, {'name': 'Internal Medicine', 'pct': 20},
            {'name': 'Vaccines', 'pct': 25}, {'name': 'Hospital', 'pct': 18},
            {'name': 'Other', 'pct': 15}
        ]
    },
    {
        'name': 'UnitedHealth Group', 'ticker': 'UNH', 'sector': 'Healthcare',
        'base_price': 520.0, 'logo_bg': '#005da6', 'logo_color': '#ffffff',
        'description': 'Health insurance and healthcare services.',
        'market_cap': '479.5B', 'pe_ratio': 21.5, 'beta': 0.51, 'dividend': 1.88,
        'volatility': 0.03,
        'products': [
            {'name': 'UnitedHealthcare', 'pct': 60}, {'name': 'Optum Health', 'pct': 20},
            {'name': 'Optum Insight', 'pct': 10}, {'name': 'Optum Rx', 'pct': 10}
        ]
    },
    {
        'name': 'ExxonMobil Corp.', 'ticker': 'XOM', 'sector': 'Energy',
        'base_price': 105.0, 'logo_bg': '#d31245', 'logo_color': '#ffffff',
        'description': 'Explores, produces, and refines crude oil and natural gas.',
        'market_cap': '421.7B', 'pe_ratio': 13.4, 'beta': 1.20, 'dividend': 3.80,
        'volatility': 0.045,
        'products': [
            {'name': 'Upstream', 'pct': 48}, {'name': 'Downstream', 'pct': 28},
            {'name': 'Chemical', 'pct': 15}, {'name': 'Corporate', 'pct': 9}
        ]
    },
    {
        'name': 'Chevron Corp.', 'ticker': 'CVX', 'sector': 'Energy',
        'base_price': 152.0, 'logo_bg': '#003399', 'logo_color': '#ffffff',
        'description': 'Integrated energy and chemicals company.',
        'market_cap': '291.4B', 'pe_ratio': 12.1, 'beta': 1.15, 'dividend': 4.20,
        'volatility': 0.042,
        'products': [
            {'name': 'Upstream Oil', 'pct': 55}, {'name': 'Downstream', 'pct': 30},
            {'name': 'Chemicals', 'pct': 10}, {'name': 'Other', 'pct': 5}
        ]
    },
    {
        'name': 'Walmart Inc.', 'ticker': 'WMT', 'sector': 'Consumer Staples',
        'base_price': 60.0, 'logo_bg': '#0071ce', 'logo_color': '#ffc220',
        'description': 'Multinational retail corporation operating hypermarkets worldwide.',
        'market_cap': '483.2B', 'pe_ratio': 27.8, 'beta': 0.51, 'dividend': 2.28,
        'volatility': 0.022,
        'products': [
            {'name': 'Walmart US', 'pct': 67}, {'name': "Sam's Club", 'pct': 13},
            {'name': 'International', 'pct': 17}, {'name': 'Other', 'pct': 3}
        ]
    },
    {
        'name': 'Coca-Cola Co.', 'ticker': 'KO', 'sector': 'Consumer Staples',
        'base_price': 60.0, 'logo_bg': '#f40009', 'logo_color': '#ffffff',
        'description': 'Manufacturer and marketer of nonalcoholic beverages worldwide.',
        'market_cap': '258.9B', 'pe_ratio': 23.4, 'beta': 0.58, 'dividend': 3.10,
        'volatility': 0.02,
        'products': [
            {'name': 'Sparkling Soft Drinks', 'pct': 69}, {'name': 'Water & Coffee', 'pct': 15},
            {'name': 'Juice & Dairy', 'pct': 9}, {'name': 'Energy & Other', 'pct': 7}
        ]
    },
    {
        'name': 'Nike Inc.', 'ticker': 'NKE', 'sector': 'Consumer Discretionary',
        'base_price': 95.0, 'logo_bg': '#111111', 'logo_color': '#ffffff',
        'description': 'Designs and markets athletic footwear, apparel, and equipment.',
        'market_cap': '142.8B', 'pe_ratio': 28.6, 'beta': 1.05, 'dividend': 1.56,
        'volatility': 0.038,
        'products': [
            {'name': 'Footwear', 'pct': 66}, {'name': 'Apparel', 'pct': 29},
            {'name': 'Equipment', 'pct': 5}
        ]
    },
    {
        'name': 'Goldman Sachs', 'ticker': 'GS', 'sector': 'Financials',
        'base_price': 440.0, 'logo_bg': '#6b9bd2', 'logo_color': '#0d1421',
        'description': 'Global investment banking, securities and investment management.',
        'market_cap': '145.6B', 'pe_ratio': 14.2, 'beta': 1.35, 'dividend': 2.75,
        'volatility': 0.048,
        'products': [
            {'name': 'Global Banking', 'pct': 35}, {'name': 'Global Markets', 'pct': 40},
            {'name': 'Asset Management', 'pct': 15}, {'name': 'Consumer', 'pct': 10}
        ]
    },
    {
        'name': 'Boeing Co.', 'ticker': 'BA', 'sector': 'Industrials',
        'base_price': 200.0, 'logo_bg': '#1d4087', 'logo_color': '#ffffff',
        'description': 'Designs and manufactures commercial and military aircraft.',
        'market_cap': '120.3B', 'pe_ratio': None, 'beta': 1.42, 'dividend': 0.0,
        'volatility': 0.06,
        'products': [
            {'name': 'Commercial Airplanes', 'pct': 50}, {'name': 'Defense', 'pct': 33},
            {'name': 'Global Services', 'pct': 17}
        ]
    },
    {
        'name': 'Caterpillar Inc.', 'ticker': 'CAT', 'sector': 'Industrials',
        'base_price': 345.0, 'logo_bg': '#ffcc00', 'logo_color': '#1a1a1a',
        'description': 'Manufactures construction and mining equipment worldwide.',
        'market_cap': '171.8B', 'pe_ratio': 15.8, 'beta': 1.02, 'dividend': 5.20,
        'volatility': 0.04,
        'products': [
            {'name': 'Construction Ind.', 'pct': 44}, {'name': 'Resource Ind.', 'pct': 25},
            {'name': 'Energy & Trans.', 'pct': 25}, {'name': 'Financial Products', 'pct': 6}
        ]
    },
]


def _generate_monthly_data(base_price, volatility):
    data = []
    start = base_price * 0.87
    end = base_price
    for i, month in enumerate(MONTHS):
        t = i / 11
        trend = start + (end - start) * t
        noise = random.uniform(-volatility * 1.5, volatility * 1.5)
        close = round(trend * (1 + noise), 2)
        high = round(close * (1 + random.uniform(0.005, volatility * 0.8)), 2)
        low = round(close * (1 - random.uniform(0.005, volatility * 0.8)), 2)
        open_ = round(low + (high - low) * random.uniform(0.2, 0.8), 2)
        data.append({
            'month': month, 'open': open_,
            'high': high, 'low': low, 'close': close,
            'volume': random.randint(18_000_000, 95_000_000)
        })
    return data


def _generate_price_history(base_price, volatility, weeks=26):
    prices = []
    p = base_price * 0.87
    end = base_price
    for i in range(weeks):
        t = i / (weeks - 1)
        trend = base_price * 0.87 + (end - base_price * 0.87) * t
        noise = random.uniform(-volatility * 2, volatility * 2)
        p = round(trend * (1 + noise), 2)
        prices.append(p)
    return prices


def _generate_predictions(price_history, weeks=6):
    recent = price_history[-4:]
    avg_change = (recent[-1] - recent[0]) / (3 * recent[0])
    predictions = []
    last = price_history[-1]
    for _ in range(weeks):
        change = avg_change + random.uniform(-0.005, 0.005)
        last = round(last * (1 + change), 2)
        predictions.append(last)
    return predictions


_GENERATED = None

def _build_all():
    global _GENERATED
    if _GENERATED is not None:
        return _GENERATED
    result = []
    for c in _COMPANIES_BASE:
        bp = c['base_price']
        vol = c['volatility']
        monthly = _generate_monthly_data(bp, vol)
        history = _generate_price_history(bp, vol)
        preds = _generate_predictions(history)
        all_highs = [m['high'] for m in monthly]
        all_lows = [m['low'] for m in monthly]
        change_pct = round(random.uniform(-3.5, 5.5), 2)
        change_val = round(bp * change_pct / 100, 2)
        result.append({
            'name': c['name'],
            'ticker': c['ticker'],
            'sector': c['sector'],
            'description': c['description'],
            'logo_bg': c['logo_bg'],
            'logo_color': c['logo_color'],
            'market_cap': c['market_cap'],
            'pe_ratio': c['pe_ratio'],
            'beta': c['beta'],
            'dividend': c['dividend'],
            'price': bp,
            'change_pct': change_pct,
            'change_val': change_val,
            'volume': f"{random.randint(20, 95)}.{random.randint(1,9)}M",
            'week52_high': max(all_highs),
            'week52_low': min(all_lows),
            'monthly_data': monthly,
            'price_history': history,
            'predictions': preds,
            'products': c['products'],
        })
    _GENERATED = result
    return result


def get_all_companies():
    return _build_all()


def get_company(ticker):
    for c in _build_all():
        if c['ticker'] == ticker:
            return c
    return None
