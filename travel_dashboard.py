import streamlit as st
import json
import os
import webbrowser
from datetime import datetime, date
from urllib.parse import quote

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Travel Mark-to-Market",
    page_icon="✈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Styling ─────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@300;400;500;600&display=swap');

  html, body, [class*="css"] {
    font-family: 'IBM Plex Sans', sans-serif;
    background-color: #0d0d0d;
    color: #e0e0e0;
  }
  h1, h2, h3 { font-family: 'IBM Plex Mono', monospace !important; }

  .dash-title {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 1.6rem; font-weight: 600; color: #ffffff;
    letter-spacing: -0.5px; margin-bottom: 0;
  }
  .dash-subtitle {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.75rem; color: #555; margin-top: 2px;
    letter-spacing: 0.5px; text-transform: uppercase;
  }
  .metric-card {
    background: #141414; border: 1px solid #222;
    border-radius: 6px; padding: 16px 20px; margin-bottom: 0; height: 90px;
  }
  .metric-label {
    font-family: 'IBM Plex Mono', monospace; font-size: 0.65rem;
    color: #555; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 4px;
  }
  .metric-value { font-family: 'IBM Plex Mono', monospace; font-size: 1.4rem; font-weight: 600; color: #ffffff; }
  .metric-sub   { font-family: 'IBM Plex Mono', monospace; font-size: 0.75rem; color: #555; margin-top: 3px; }
  .metric-pos   { color: #ef4444; }
  .metric-neg   { color: #22c55e; }

  .flight-route {
    font-family: 'IBM Plex Mono', monospace; font-size: 1.05rem;
    font-weight: 600; color: #ffffff; letter-spacing: 1px;
  }
  .flight-meta  { font-family: 'IBM Plex Sans', sans-serif; font-size: 0.78rem; color: #555; margin-top: 2px; }
  .price-was    { font-family: 'IBM Plex Mono', monospace; font-size: 0.78rem; color: #444; text-decoration: line-through; }
  .price-now    { font-family: 'IBM Plex Mono', monospace; font-size: 1.1rem; font-weight: 600; color: #ffffff; }
  .signal-buy   { color: #22c55e; font-weight: 600; font-family: 'IBM Plex Mono', monospace; font-size: 0.78rem; }
  .signal-risk  { color: #ef4444; font-weight: 600; font-family: 'IBM Plex Mono', monospace; font-size: 0.78rem; }
  .signal-flat  { color: #555;    font-weight: 400; font-family: 'IBM Plex Mono', monospace; font-size: 0.78rem; }

  .section-header {
    font-family: 'IBM Plex Mono', monospace; font-size: 0.7rem; color: #444;
    text-transform: uppercase; letter-spacing: 2px;
    border-bottom: 1px solid #1e1e1e; padding-bottom: 6px; margin: 24px 0 14px 0;
  }
  .stButton > button {
    font-family: 'IBM Plex Mono', monospace !important; font-size: 0.72rem !important;
    background: #1a1a1a !important; color: #888 !important;
    border: 1px solid #2a2a2a !important; border-radius: 4px !important;
    padding: 4px 12px !important; transition: all 0.2s !important;
  }
  .stButton > button:hover { background: #222 !important; color: #ccc !important; border-color: #444 !important; }

  .stTextInput input, .stNumberInput input, .stDateInput input {
    background: #141414 !important; border: 1px solid #2a2a2a !important;
    color: #e0e0e0 !important; font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.85rem !important; border-radius: 4px !important;
  }
  .stSelectbox > div > div { background: #141414 !important; border: 1px solid #2a2a2a !important; color: #e0e0e0 !important; }
  label {
    font-family: 'IBM Plex Mono', monospace !important; font-size: 0.7rem !important;
    color: #555 !important; text-transform: uppercase !important; letter-spacing: 0.5px !important;
  }
  .streamlit-expanderHeader { font-family: 'IBM Plex Mono', monospace !important; font-size: 0.78rem !important; color: #555 !important; }

  #MainMenu { visibility: hidden; }
  footer     { visibility: hidden; }
  header     { visibility: hidden; }

  .status-bar {
    font-family: 'IBM Plex Mono', monospace; font-size: 0.68rem; color: #444;
    border-top: 1px solid #1a1a1a; padding-top: 8px; margin-top: 24px;
  }
  .airline-badge {
    display: inline-block; font-family: 'IBM Plex Mono', monospace;
    font-size: 0.65rem; font-weight: 500; padding: 2px 7px; border-radius: 3px;
    margin-right: 6px; text-transform: uppercase; letter-spacing: 0.5px;
  }
  .badge-united    { background: #1a2744; color: #6b9ae8; border: 1px solid #1e3060; }
  .badge-delta     { background: #1a1a2e; color: #7b7be8; border: 1px solid #25254a; }
  .badge-southwest { background: #1a2a1a; color: #e8a83c; border: 1px solid #2a3a1a; }
  .badge-american  { background: #2a1a1a; color: #e87b7b; border: 1px solid #3a2020; }
  .badge-other     { background: #1e1e1e; color: #888;    border: 1px solid #2a2a2a; }

  .exp-badge {
    display: inline-block; font-family: 'IBM Plex Mono', monospace;
    font-size: 0.6rem; font-weight: 500; padding: 1px 6px; border-radius: 3px;
  }
  .exp-personal { background: #1e1e1e; color: #555;    border: 1px solid #2a2a2a; }
  .exp-business { background: #1a2a1a; color: #4ade80; border: 1px solid #2a3a2a; }
  .exp-trading  { background: #1a1a2a; color: #818cf8; border: 1px solid #2a2a3a; }
  .exp-split    { background: #2a2a1a; color: #fbbf24; border: 1px solid #3a3a2a; }

  .edit-panel {
    background: #111; border: 1px solid #222; border-radius: 6px;
    padding: 14px 16px; margin: 4px 0 8px 0;
  }
  div[data-testid="stHorizontalBlock"] { gap: 10px; }
</style>
""", unsafe_allow_html=True)

# ── Constants ───────────────────────────────────────────────────────────────────
DATA_FILE    = "flights.json"
AIRLINES     = ["United", "Delta", "Southwest", "American", "British Airways", "Cathay Pacific", "Other"]
EXPENSE_CATS = ["Personal", "Business (LLC)", "Trading", "Split"]

DEFAULT_FLIGHTS = [
    {
        "id": 1, "airline": "United", "flight_num": "UA 1222",
        "origin": "PHX", "destination": "EWR", "date": "2026-05-13",
        "original_price": 269.0, "current_price": 269.0, "currency": "USD",
        "notes": "Nonstop · Economy · Boeing 737 MAX 9 · 4h 48m",
        "last_checked": None, "expense_cat": "Personal", "biz_pct": 0,
    },
    {
        "id": 2, "airline": "Delta", "flight_num": "DL 2577",
        "origin": "EWR", "destination": "DTW", "date": "2026-05-19",
        "original_price": 274.0, "current_price": 274.0, "currency": "USD",
        "notes": "Nonstop · Main · 1h 56m",
        "last_checked": None, "expense_cat": "Personal", "biz_pct": 0,
    },
    {
        "id": 3, "airline": "Southwest", "flight_num": "WN 884",
        "origin": "DTW", "destination": "DEN", "date": "2026-05-28",
        "original_price": 166.0, "current_price": 166.0, "currency": "USD",
        "notes": "Nonstop · Basic · 3h 10m · 6:25am",
        "last_checked": None, "expense_cat": "Personal", "biz_pct": 0,
    },
]

# ── Persistence ─────────────────────────────────────────────────────────────────
def load_flights():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
        for fl in data:                          # migrate old records
            fl.setdefault("expense_cat", "Personal")
            fl.setdefault("biz_pct", 0)
            fl.setdefault("notes", "")
            fl.setdefault("flight_num", "")
        return data
    return DEFAULT_FLIGHTS

def save_flights(flights):
    with open(DATA_FILE, "w") as f:
        json.dump(flights, f, indent=2)

# ── Helpers ─────────────────────────────────────────────────────────────────────
def is_past(fl):
    try:
        return datetime.strptime(fl["date"], "%Y-%m-%d").date() < date.today()
    except Exception:
        return False

def sort_by_date(flights):
    return sorted(flights, key=lambda f: f.get("date", "9999-99-99"))

def time_since(ts):
    if not ts:
        return "not yet checked"
    try:
        d = datetime.utcnow() - datetime.strptime(ts, "%Y-%m-%d %H:%M UTC")
        if d.total_seconds() < 3600:   return f"checked {int(d.total_seconds()/60)}m ago"
        if d.days == 0:                return f"checked {int(d.total_seconds()/3600)}h ago"
        if d.days == 1:                return "checked yesterday"
        return f"checked {d.days}d ago"
    except Exception:
        return f"checked {ts}"

def get_signal(orig, cur):
    if orig == 0: return "flat", 0.0
    pct = (cur - orig) / orig * 100
    if pct <= -5:  return "drop", pct
    if pct >= 10:  return "spike", pct
    return "flat", pct

def signal_html(sig, pct):
    if sig == "drop":  return f'<span class="signal-buy">▼ DROPPED {abs(pct):.1f}% — consider booking</span>'
    if sig == "spike": return f'<span class="signal-risk">▲ UP {pct:.1f}% — risk of further increase</span>'
    arrow = "▲" if pct > 0 else ("▼" if pct < 0 else "—")
    return f'<span class="signal-flat">{arrow} {pct:+.1f}% — stable</span>'

def airline_badge_html(airline):
    a = airline.lower()
    cls = ("badge-united"    if "united"    in a else
           "badge-delta"     if "delta"     in a else
           "badge-southwest" if "southwest" in a else
           "badge-american"  if "american"  in a else "badge-other")
    return f'<span class="airline-badge {cls}">{airline}</span>'

def expense_badge_html(cat, pct):
    c = cat.lower()
    cls = ("exp-business" if "business" in c else
           "exp-trading"  if "trading"  in c else
           "exp-split"    if "split"    in c else "exp-personal")
    label = cat if pct == 0 else f"{cat} · {pct}%"
    return f'<span class="exp-badge {cls}">{label}</span>'

def build_url(airline, origin, destination, date_str):
    a = airline.lower()
    try: dt = datetime.strptime(date_str, "%Y-%m-%d")
    except Exception: dt = None

    if "united" in a:
        dest_p = quote("NEW YORK, NY, US (ALL AIRPORTS)") if destination in ["EWR","JFK","LGA"] else destination
        return (f"https://www.united.com/en/us/fsr/choose-flights"
                f"?f={origin}&t={dest_p}&d={date_str}&tt=1&sc=7&px=1&taxng=1&newHP=True&clm=7&st=bestmatches&tqp=R")

    if "delta" in a:
        dm = dt.strftime("%m/%d/%Y") if dt else date_str
        return (f"https://www.delta.com/us/en/booking/book-a-flight"
                f"?tripType=ONE_WAY&originAirportCode={origin}"
                f"&destinationAirportCode={destination}&departureDate={dm}&passengerCount=1&adults=1")

    if "southwest" in a:
        ds = dt.strftime("%Y-%m-%d") if dt else date_str
        return (f"https://www.southwest.com/air/booking/select-depart.html"
                f"?adultPassengersCount=1&adultsCount=1&departureDate={ds}"
                f"&departureTimeOfDay=ALL_DAY&destinationAirportCode={destination}"
                f"&fareType=USD&originationAirportCode={origin}&passengerType=ADULT&tripType=oneway")

    if "american" in a:
        ds = dt.strftime("%Y-%m-%d") if dt else date_str
        return (f"https://www.aa.com/booking/find-flights"
                f"?locale=en_US&pax=1&adult=1&type=OneWay&searchType=Revenue&cabin=W&carriers=ALL"
                f'&slices=[{{"orig":"{origin}","dest":"{destination}","date":"{ds}"}}]')

    if "british" in a:
        ds = dt.strftime("%d%m%y") if dt else date_str
        return (f"https://www.britishairways.com/travel/fx/public/en_us"
                f"?eId=106014&from={origin}&to={destination}&depart={ds}&numAdults=1&cabin=M")

    if "cathay" in a:
        ds = dt.strftime("%Y-%m-%d") if dt else date_str
        return (f"https://www.cathaypacific.com/cx/en_US/book-a-trip/flights/search-flights.html"
                f"?type=OW&origin={origin}&destination={destination}&outboundDate={ds}&adults=1")

    ds = dt.strftime("%Y-%m-%d") if dt else date_str
    return f"https://www.google.com/travel/flights?q=flights+from+{origin}+to+{destination}+on+{ds}"

def metric_card(label, value, sub=""):
    sub_html = f'<div class="metric-sub">{sub}</div>' if sub else ""
    return f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{value}</div>{sub_html}</div>'

# ── Session state ────────────────────────────────────────────────────────────────
if "flights"          not in st.session_state: st.session_state.flights          = load_flights()
if "show_add"         not in st.session_state: st.session_state.show_add         = False
if "edit_price_id"    not in st.session_state: st.session_state.edit_price_id    = None
if "edit_details_id"  not in st.session_state: st.session_state.edit_details_id  = None

all_flights    = sort_by_date(st.session_state.flights)
active_flights = [f for f in all_flights if not is_past(f)]
past_flights   = [f for f in all_flights if is_past(f)]

# ── Header ───────────────────────────────────────────────────────────────────────
hc1, hc2 = st.columns([3, 1])
with hc1:
    st.markdown('<div class="dash-title">✈ TRAVEL MARK-TO-MARKET</div>', unsafe_allow_html=True)
    st.markdown('<div class="dash-subtitle">Direct · No agents · Real prices</div>', unsafe_allow_html=True)
with hc2:
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("＋ Add Flight", key="btn_toggle_add"):
        st.session_state.show_add = not st.session_state.show_add
        st.rerun()

# ── Summary metrics ──────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">Summary — Upcoming</div>', unsafe_allow_html=True)

tot_orig = sum(f["original_price"] for f in active_flights)
tot_cur  = sum(f["current_price"]  for f in active_flights)
tot_d    = tot_cur - tot_orig
tot_pct  = (tot_d / tot_orig * 100) if tot_orig else 0
drops    = sum(1 for f in active_flights if get_signal(f["original_price"], f["current_price"])[0] == "drop")
spikes   = sum(1 for f in active_flights if get_signal(f["original_price"], f["current_price"])[0] == "spike")

deductible = sum(
    f["current_price"] * f.get("biz_pct", 0) / 100
    for f in active_flights
    if f.get("expense_cat","") != "Personal"
)

mc1, mc2, mc3, mc4, mc5, mc6 = st.columns(6)
with mc1: st.markdown(metric_card("Legs ahead", str(len(active_flights))), unsafe_allow_html=True)
with mc2: st.markdown(metric_card("Original", f"${tot_orig:,.0f}"), unsafe_allow_html=True)
with mc3: st.markdown(metric_card("Current",  f"${tot_cur:,.0f}"), unsafe_allow_html=True)
with mc4:
    if tot_d == 0:    sub = '<span class="metric-sub">— no change</span>'
    elif tot_d < 0:   sub = f'<span class="metric-neg">▼ ${abs(tot_d):,.0f} saved</span>'
    else:             sub = f'<span class="metric-pos">▲ ${tot_d:,.0f} more</span>'
    st.markdown(metric_card("Δ Cost", f"{tot_pct:+.1f}%", sub), unsafe_allow_html=True)
with mc5:
    sigs = f'🟢 {drops} drop{"s" if drops!=1 else ""} &nbsp;🔴 {spikes} spike{"s" if spikes!=1 else ""}'
    st.markdown(metric_card("Signals", f"{drops+spikes} active", sigs), unsafe_allow_html=True)
with mc6:
    ded_sub = '<span style="color:#818cf8;font-size:0.72rem">LLC · Trading</span>' if deductible > 0 else '<span class="metric-sub">— none tagged</span>'
    st.markdown(metric_card("Est. Deductible", f"${deductible:,.0f}", ded_sub), unsafe_allow_html=True)

# ── Add flight form ──────────────────────────────────────────────────────────────
if st.session_state.show_add:
    st.markdown('<div class="section-header">Add New Flight</div>', unsafe_allow_html=True)
    with st.container():
        r1c1, r1c2, r1c3, r1c4 = st.columns(4)
        with r1c1: na_airline = st.selectbox("Airline", AIRLINES, key="na_airline")
        with r1c2: na_fnum    = st.text_input("Flight #", placeholder="UA 1234", key="na_fnum")
        with r1c3: na_orig    = st.text_input("From (IATA)", placeholder="PHX", max_chars=3, key="na_orig").upper()
        with r1c4: na_dest    = st.text_input("To (IATA)",   placeholder="LAX", max_chars=3, key="na_dest").upper()

        r2c1, r2c2, r2c3, r2c4 = st.columns(4)
        with r2c1: na_date    = st.date_input("Departure Date", key="na_date", min_value=date.today())
        with r2c2: na_price   = st.number_input("Price seen ($)", min_value=0.0, step=1.0, key="na_price")
        with r2c3: na_expcat  = st.selectbox("Expense Category", EXPENSE_CATS, key="na_expcat")
        with r2c4: na_bizpct  = st.number_input("Business % allocation", min_value=0, max_value=100, step=5, value=0, key="na_bizpct")

        na_notes = st.text_input("Notes  (cabin · duration · stops)", placeholder="Nonstop · Economy · 5h", key="na_notes")

        sc1, sc2, _ = st.columns([1, 1, 5])
        with sc1:
            if st.button("Save Flight", key="btn_save_new"):
                if na_orig and na_dest and na_price > 0:
                    new_id = max((f["id"] for f in st.session_state.flights), default=0) + 1
                    st.session_state.flights.append({
                        "id": new_id, "airline": na_airline, "flight_num": na_fnum,
                        "origin": na_orig, "destination": na_dest,
                        "date": na_date.strftime("%Y-%m-%d"),
                        "original_price": na_price, "current_price": na_price,
                        "currency": "USD", "notes": na_notes,
                        "last_checked": None, "expense_cat": na_expcat, "biz_pct": na_bizpct,
                    })
                    save_flights(st.session_state.flights)
                    st.session_state.show_add = False
                    st.rerun()
                else:
                    st.error("Origin, destination and price are required.")
        with sc2:
            if st.button("Cancel", key="btn_cancel_new"):
                st.session_state.show_add = False
                st.rerun()

# ── Flight row renderer ──────────────────────────────────────────────────────────
def render_row(fl, dim=False):
    fid = fl["id"]
    sig, pct = get_signal(fl["original_price"], fl["current_price"])
    url = build_url(fl["airline"], fl["origin"], fl["destination"], fl["date"])
    op  = "opacity:0.38;" if dim else ""

    try:    dt_str = datetime.strptime(fl["date"], "%Y-%m-%d").strftime("%b %d, %Y")
    except: dt_str = fl["date"]

    ci, cp, ca = st.columns([4, 2, 3])

    with ci:
        st.markdown(f"""
        <div style="padding:10px 0;{op}">
          {airline_badge_html(fl['airline'])}
          <span class="flight-route">{fl['origin']} → {fl['destination']}</span>
          &nbsp;{expense_badge_html(fl.get('expense_cat','Personal'), fl.get('biz_pct',0))}
          <div class="flight-meta">
            {dt_str} &nbsp;·&nbsp; {fl.get('flight_num','')} &nbsp;·&nbsp; {fl.get('notes','')}
          </div>
        </div>""", unsafe_allow_html=True)

    with cp:
        was   = "" if fl["original_price"] == fl["current_price"] else f'<div class="price-was">${fl["original_price"]:,.0f}</div>'
        deduct = fl["current_price"] * fl.get("biz_pct",0) / 100
        ded_str = f'<div style="color:#444;font-family:IBM Plex Mono,monospace;font-size:0.65rem;margin-top:2px">est. deductible ${deduct:,.0f}</div>' if deduct > 0 else ""
        st.markdown(f"""
        <div style="padding:10px 0;{op}">
          {was}
          <div class="price-now">${fl["current_price"]:,.0f}</div>
          <div class="flight-meta">{signal_html(sig, pct)}</div>
          <div style="color:#333;font-family:IBM Plex Mono,monospace;font-size:0.65rem;margin-top:2px">{time_since(fl.get('last_checked'))}</div>
          {ded_str}
        </div>""", unsafe_allow_html=True)

    with ca:
        st.markdown("<div style='padding-top:10px'>", unsafe_allow_html=True)
        b1, b2, b3, b4 = st.columns(4)

        with b1:
            if st.button("🔗", key=f"chk_{fid}", help=f"Open {fl['airline']} — {fl['origin']}→{fl['destination']}"):
                webbrowser.open(url)
                for f in st.session_state.flights:
                    if f["id"] == fid:
                        f["last_checked"] = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
                save_flights(st.session_state.flights)
                st.toast(f"Opened {fl['airline']} · {fl['origin']}→{fl['destination']}", icon="✈")
                st.rerun()

        with b2:
            if st.button("💲", key=f"ep_{fid}", help="Update price"):
                st.session_state.edit_price_id   = None if st.session_state.edit_price_id == fid else fid
                st.session_state.edit_details_id = None
                st.rerun()

        with b3:
            if st.button("✏", key=f"ed_{fid}", help="Edit details"):
                st.session_state.edit_details_id = None if st.session_state.edit_details_id == fid else fid
                st.session_state.edit_price_id   = None
                st.rerun()

        with b4:
            if st.button("🗑", key=f"dl_{fid}", help="Remove"):
                st.session_state.flights = [f for f in st.session_state.flights if f["id"] != fid]
                save_flights(st.session_state.flights)
                st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

    # ── Inline price update ──
    if st.session_state.edit_price_id == fid:
        with st.container():
            st.markdown('<div class="edit-panel">', unsafe_allow_html=True)
            pc1, pc2, pc3, _ = st.columns([2, 1, 1, 3])
            with pc1:
                new_p = st.number_input(
                    f"New price  {fl['origin']}→{fl['destination']}",
                    value=float(fl["current_price"]), min_value=0.0, step=1.0,
                    key=f"np_{fid}"
                )
            with pc2:
                st.markdown("<br>", unsafe_allow_html=True)
                if st.button("Update", key=f"up_{fid}"):
                    for f in st.session_state.flights:
                        if f["id"] == fid:
                            f["current_price"] = new_p
                            f["last_checked"]  = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
                    save_flights(st.session_state.flights)
                    st.session_state.edit_price_id = None
                    st.rerun()
            with pc3:
                st.markdown("<br>", unsafe_allow_html=True)
                if st.button("Cancel", key=f"upc_{fid}"):
                    st.session_state.edit_price_id = None
                    st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

    # ── Inline details edit ──
    if st.session_state.edit_details_id == fid:
        with st.container():
            st.markdown('<div class="edit-panel">', unsafe_allow_html=True)
            dc1, dc2, dc3, dc4 = st.columns(4)
            with dc1:
                idx = AIRLINES.index(fl["airline"]) if fl["airline"] in AIRLINES else len(AIRLINES)-1
                e_airline = st.selectbox("Airline", AIRLINES, index=idx, key=f"da_{fid}")
            with dc2:
                e_fnum = st.text_input("Flight #", value=fl.get("flight_num",""), key=f"df_{fid}")
            with dc3:
                e_orig = st.text_input("From (IATA)", value=fl["origin"], max_chars=3, key=f"do_{fid}").upper()
            with dc4:
                e_dest = st.text_input("To (IATA)", value=fl["destination"], max_chars=3, key=f"dd_{fid}").upper()

            dd1, dd2, dd3, dd4 = st.columns(4)
            with dd1:
                try:    init_d = datetime.strptime(fl["date"], "%Y-%m-%d").date()
                except: init_d = date.today()
                e_date = st.date_input("Departure Date", value=init_d, key=f"dt_{fid}")
            with dd2:
                e_exp = st.selectbox("Expense Category", EXPENSE_CATS,
                                     index=EXPENSE_CATS.index(fl.get("expense_cat","Personal"))
                                     if fl.get("expense_cat","Personal") in EXPENSE_CATS else 0,
                                     key=f"de_{fid}")
            with dd3:
                e_biz = st.number_input("Business % allocation", min_value=0, max_value=100, step=5,
                                        value=int(fl.get("biz_pct",0)), key=f"db_{fid}")
            with dd4:
                pass  # spacer

            e_notes = st.text_input("Notes", value=fl.get("notes",""), key=f"dn_{fid}")

            ds1, ds2, _ = st.columns([1, 1, 5])
            with ds1:
                if st.button("Save Changes", key=f"ds_{fid}"):
                    for f in st.session_state.flights:
                        if f["id"] == fid:
                            f["airline"]     = e_airline
                            f["flight_num"]  = e_fnum
                            f["origin"]      = e_orig
                            f["destination"] = e_dest
                            f["date"]        = e_date.strftime("%Y-%m-%d")
                            f["expense_cat"] = e_exp
                            f["biz_pct"]     = e_biz
                            f["notes"]       = e_notes
                    save_flights(st.session_state.flights)
                    st.session_state.edit_details_id = None
                    st.rerun()
            with ds2:
                if st.button("Cancel", key=f"dc_{fid}"):
                    st.session_state.edit_details_id = None
                    st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

    st.divider()

# ── Active flights ────────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">Upcoming Flights</div>', unsafe_allow_html=True)
if not active_flights:
    st.markdown('<div style="color:#444;font-family:IBM Plex Mono,monospace;font-size:0.8rem;padding:20px 0">No upcoming flights — add one above.</div>', unsafe_allow_html=True)
else:
    for fl in active_flights:
        render_row(fl)

# ── Decision queue ────────────────────────────────────────────────────────────────
action_flights = [f for f in active_flights if get_signal(f["original_price"], f["current_price"])[0] != "flat"]
if action_flights:
    st.markdown('<div class="section-header">Decision Queue</div>', unsafe_allow_html=True)
    for f in action_flights[:5]:
        sig, pct = get_signal(f["original_price"], f["current_price"])
        icon   = "🟢" if sig == "drop" else "🔴"
        action = f"down {abs(pct):.1f}% — consider booking now" if sig == "drop" \
                 else f"up {pct:.1f}% — review before price climbs"
        st.markdown(f"{icon} **{f['origin']} → {f['destination']}** ({f['airline']} · {f['date']}) — price is {action}")

# ── Past flights (collapsed) ──────────────────────────────────────────────────────
if past_flights:
    past_spend  = sum(f["current_price"] for f in past_flights)
    past_deduct = sum(f["current_price"] * f.get("biz_pct",0)/100 for f in past_flights)
    with st.expander(f"▸ Past Flights  ·  {len(past_flights)} legs  ·  ${past_spend:,.0f} spent  ·  ${past_deduct:,.0f} est. deductible", expanded=False):
        for fl in past_flights:
            render_row(fl, dim=True)

# ── Status bar ────────────────────────────────────────────────────────────────────
now_str = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
st.markdown(
    f'<div class="status-bar">Last render: {now_str} &nbsp;·&nbsp; '
    f'{len(active_flights)} upcoming · {len(past_flights)} past &nbsp;·&nbsp; '
    f'flights.json &nbsp;·&nbsp; Ctrl+R to refresh</div>',
    unsafe_allow_html=True
)