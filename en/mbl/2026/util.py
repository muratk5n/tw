import pandas as pd, numpy as np, sys, datetime, subprocess, textwrap
import matplotlib.pyplot as plt, folium, json, re, codecs, yfinance as yf
import requests, urllib.request, os, fredapi, bdm, zipfile, math
from bs4 import BeautifulSoup
from curl_cffi import requests
import sentinel2

def trump_approval():
    # https://www.realclearpolling.com/polls/approval/donald-trump/approval-rating
    # LV = Likely Voters, RV = Registered Voters
    df = pd.read_csv('djt_approval.csv',index_col='Date')
    df.index = pd.to_datetime(df.index,format='%d-%m-%Y')
    df = df.reindex(pd.date_range(start=df.index.min(),
                                  end=df.index.max(),
                                  freq='1D')).interpolate()    
    df['net'] = df.Approve - df.Disprove
    df['net'].plot(grid=True,title='POTUS Net Approval - ' + datetime.datetime.now().strftime("%m/%d"))    
    print (df['net'].tail(6))
    plt.savefig('/tmp/approval.jpg')
    return df

def get_pd(): return pd

def get_bdm(): return bdm

def get_sentinel2(): return sentinel2

def get_gmd(): return pd.read_csv("/opt/Downloads/gmd/gmd.csv")

def two_plot(df, col1, col2):
    plt.figure(figsize=(12,5))
    ax1 = df[col1].plot(color='blue', grid=True, label=col1)
    ax2 = df[col2].plot(color='red', grid=True, label=col2,secondary_y=True)
    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    plt.legend(h1+h2, l1+l2, loc=2)
    
def stats1():
    fig, axes = plt.subplots(3, 1)
    df1 = get_fred(2025,"GASREGW")
    df1.plot(ax=axes[0],legend=False,title="Gas $/Gallon - " + str(float(df1.GASREGW.tail(1))))
    df2 = get_fred(2025,"DCOILWTICO").interpolate()
    df2.plot(ax=axes[1],legend=False,title="Crude WTI $/Barrel - " + str(float(df2.DCOILWTICO.tail(1))))
    df3 = get_fred(2026,"SP500").interpolate()
    df3.plot(ax=axes[2],legend=False,title="S&P 500 - "  + str(float(df3.SP500.tail(1))) )
    plt.tight_layout()
    plt.savefig('/tmp/out.jpg')    

def stats2():
    fig, axes = plt.subplots(3, 1)
    df1 = get_fred(2025,"GASREGW")
    df1.plot(ax=axes[0],legend=False,title="Gas $/Gallon: " + str(float(df1.GASREGW.tail(1))))
    df2 = get_fred(2025,"DCOILWTICO").interpolate()
    df2.plot(ax=axes[1],legend=False,title="Crude WTI $/Barrel: " + str(float(df2.DCOILWTICO.tail(1))))
    df3 = pd.read_csv('djt_approval.csv',index_col='Date')
    df3.index = pd.to_datetime(df3.index,format='%d-%m-%Y')
    df3 = df3.reindex(pd.date_range(start=df3.index.min(),
                                    end=df3.index.max(),
                                    freq='1D')).interpolate()    
    df3['net'] = df3.Approve - df3.Disprove
    df3 = df3.tail(200)
    tmp = np.round(float(df3['net'].tail(1)),1)
    df3['net'].plot(ax=axes[2],grid=True,title='POTUS Net Approval: ' + str(tmp) + '%' )

    plt.tight_layout()
    plt.savefig('/tmp/out.jpg')    

def llm1(prompt):
    command = ["ollama", "run", "qwen3.5:397b-cloud", prompt]    
    result = subprocess.run(command, capture_output=True, check=True)    
    raw_output = result.stdout.decode('utf-8')
    pattern = r"(?si)Thinking\.\.\..*?done thinking\.\n?"
    clean_text = re.sub(pattern, "", raw_output)
    print (clean_text.strip())

def llm2(prompt):
    command = ["ollama", "run", "gpt-oss:120b-cloud", prompt]    
    result = subprocess.run(command, capture_output=True, check=True)    
    raw_output = result.stdout.decode('utf-8')
    pattern = r"(?si)Thinking\.\.\..*?done thinking\.\n?"
    clean_text = re.sub(pattern, "", raw_output)
    clean_text = clean_text.replace("\[","$$")
    clean_text = clean_text.replace("\]","$$")
    clean_text = clean_text.replace("\(","$")
    clean_text = clean_text.replace("\)","$")
    
    print (clean_text.strip())

def llm3(prompt):
    command = ["ollama", "run", "gemma4:31b-cloud", prompt]    
    result = subprocess.run(command, capture_output=True, check=True)    
    raw_output = result.stdout.decode('utf-8')
    pattern = r"(?si)Thinking\.\.\..*?done thinking\.\n?"
    clean_text = re.sub(pattern, "", raw_output)
    clean_text = clean_text.replace("\[","$$")
    clean_text = clean_text.replace("\]","$$")
    clean_text = clean_text.replace("\(","$")
    clean_text = clean_text.replace("\)","$")
    
    print (clean_text.strip())

    
def plot_crises():
    plt.axvspan('1980-01-01', '1982-11-01', color='y', alpha=0.5, lw=0)
    plt.axvspan('1987-10-06', '1988-01-01', color='y', alpha=0.5, lw=0)
    plt.axvspan('1990-09-01', '1991-07-01', color='y', alpha=0.5, lw=0)
    plt.axvspan('2001-03-01', '2001-10-27', color='y', alpha=0.5, lw=0)
    plt.axvspan('2007-12-22', '2009-05-09', color='y', alpha=0.5, lw=0)
    plt.axvspan('2020-01-03', '2020-07-09', color='y', alpha=0.5, lw=0)    
    
def get_yahoo_ticker(year, ticker):
    d1 = datetime.datetime.strptime(str(year) + "-01-01", "%Y-%m-%d").timestamp()
    d2 = datetime.datetime.now().timestamp()    
    url = "https://query2.finance.yahoo.com/v8/finance/chart/%s?period1=%d&period2=%d&interval=1d&events=history&includeAdjustedClose=true" 
    url = url % (ticker,int(d1),int(d2))
    req = urllib.request.Request(
        url, 
        data=None, 
        headers={
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_3) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/35.0.1916.47 Safari/537.36'
        }
    )    
    r = urllib.request.urlopen(req).read()
    res = json.loads(r)
    ts = res['chart']['result'][0]['timestamp']
    adjclose = res['chart']['result'][0]['indicators']['adjclose'][0]['adjclose']
    ts = [datetime.datetime.fromtimestamp(x).strftime("%Y-%m-%d") for x in ts]
    df = pd.DataFrame(adjclose,index=pd.to_datetime(ts),columns=[ticker])
    return df

def get_yahoo_tickers(year,tickers):
    res = []; cols = []
    for ticker in tickers:
        p = get_yahoo_ticker(year,ticker)
        res.append(p)
    
    dfall = pd.concat(res,axis=1)
    dfall.columns = tickers
    return dfall

def data_synth_1():
   N = 200
   X = np.linspace(-2*np.pi,2*np.pi,N)
   y = np.sin(X) + np.random.standard_normal(size=N)*0.2
   df = pd.DataFrame(y,index=X)
   df.columns = ['ydata']
   return df

def map_usnavy(infile,outfile):
    df = pd.read_csv(infile,sep=',')
    m = folium.Map(location=[0,0], zoom_start=3)
    folium.TileLayer(tiles="https://{s}.google.com/vt/lyrs=m&x={x}&y={y}&z={z}",
            name='subdomains2',
            attr='attribution',
            subdomains= ['mt0', 'mt1', 'mt2', 'mt3'],
    ).add_to(m)    
    for idx, (ship,lat,lon) in df.iterrows():
        folium.Marker([lat + np.random.uniform(-0.5,0.5),
                       lon + np.random.uniform(-0.5,0.5)],
                      popup=folium.Popup(ship)).add_to(m)
    m.save(outfile)    

def elev_at(lat,lon):
    data = '[[%f,%f]]' % (lat,lon)
    response = requests.post('https://elevation.racemap.com/api',
                             headers={'Content-Type': 'application/json',},
                             data=data)
    res = response.text
    return int(json.loads(res)[0])

def get_fred(year, series_list):
    if isinstance(series_list, str):
        series_list = [series_list]        
    params = json.loads(open(os.environ['HOME'] + "/.twkeys.json").read())
    api_key = params["fred"]
    
    start_date = f"{year}-01-01"
    f = fredapi.Fred(api_key=api_key)
    
    data_dict = {}
    for series in series_list:
        data_dict[series] = f.get_series(series, observation_start=start_date)
    
    df = pd.DataFrame(data_dict)    
    return df

def flip_c(arg):
    return [[x[1],x[0]] for x in arg]

def map_coords(center, coords, lines={}, zoom=5, colors={}, outfile="/tmp/out.html"):
    m = folium.Map(location=center, zoom_start=zoom)
    folium.TileLayer(tiles="https://{s}.google.com/vt/lyrs=m&x={x}&y={y}&z={z}",
            name='subdomains2',
            attr='attribution',
            subdomains= ['mt0', 'mt1', 'mt2', 'mt3'],
    ).add_to(m)
    for key,val in coords.items():
        folium.Marker(val, popup=folium.Popup(key, show=True)).add_to(m)
    for key,val in lines.items():
        c = colors[key] if key in colors else "blue"
        folium.PolyLine(val, color=c, popup=folium.Popup(key, show=True)).add_to(m)
    m.save(outfile)

def map_polys(center, polys, poi={}, lines={}, zoom=5, outfile="/tmp/out.html"):
    """
    Simply plot multiple polygons that are lists of list of lists (coordinates)
    """
    m = folium.Map(location=center, zoom_start=zoom)
    folium.TileLayer(tiles="https://{s}.google.com/vt/lyrs=m&x={x}&y={y}&z={z}",
            name='subdomains2',
            attr='attribution',
            subdomains= ['mt0', 'mt1', 'mt2', 'mt3'],
    ).add_to(m)
    for key,val in poi.items():
        folium.Marker(val, popup=folium.Popup(key, show=False)).add_to(m)
    for poly in polys:
        folium.Polygon(poly, color="red").add_to(m)        
    for key,val in lines.items():
        folium.PolyLine(val, color='red', popup=folium.Popup(key, show=True)).add_to(m)
    m.save(outfile)
    
def schiller_conv():
    
    file_path = os.environ['HOME'] + '/Downloads/ie_data.xls'  # Update this if your file is named differently
    df = pd.read_excel(file_path, sheet_name='Data', skiprows=7)
    df.columns = df.columns.str.strip()
    required_columns = ['Date', 'P', 'E', 'D', 'CPI']
    df_filtered = df[required_columns].dropna().copy()

    def format_shiller_date(date_val):    
        date_str = str(date_val).strip()
        year, month_fraction = date_str.split('.')
        if len(month_fraction) == 1:
            if month_fraction == '1':
                month = 10
            else:
                month = int(month_fraction)
        else:
            month = int(month_fraction)

        if month < 1 or month > 12:
            return None

        return f"{year}-{month:02d}-01"

    df_filtered['Date'] = df_filtered['Date'].apply(format_shiller_date)
    df_filtered = df_filtered.dropna(subset=['Date'])
    df_filtered = df_filtered.rename(columns={
        'P': 'S&P Comp P',
        'D': 'Dividends D',
        'E': 'Earnings E',
        'C': 'Consumer Price Index CPI'
    })

    output_csv = 'schiller.csv'
    df_filtered.to_csv(output_csv, index=False)

def mov_profit(budget, gross):
  marketing = budget / 2
  return float(np.round(gross - (budget + marketing + gross*0.4),2))
    
def rottentomatoes(movie):
    rel = movie.replace(" ", "_").lower()
    url = f"https://www.rottentomatoes.com/m/{rel}"
    response = requests.get(url, impersonate="chrome")           
    audience = re.findall('"audienceScore.*?"scorePercent":"(\d\d)%"',response.text, re.DOTALL)
    critics = re.findall('"criticsScore.*?"scorePercent":"(\d\d)%"',response.text, re.DOTALL)
    return {"critics": critics[0], "audience": audience[1]}

def random_ufo_sighting():
    with zipfile.ZipFile('/opt/Downloads/ufo/ufo.csv.zip', 'r') as z:
        ufo = pd.read_csv(z.open('ufo.csv'),sep=',',parse_dates=['DateOccurred'])    

    row = ufo.sample(1)
    row = row[['DateOccurred','LongDescription','Location']]
    row = row.iloc[0]
    row = row.values
    print (row[0])
    print (row[2])
    mls = row[1]
    mls = mls.replace("&rsquo;","'")
    mls = mls.replace('&quot;','"')
    mls = mls.replace("&apos;","'")
    print (textwrap.fill(mls, width=80))

def boxofficemojo(q):
    q = q.replace(" ","+").lower()
    url = "https://www.boxofficemojo.com/search/?q=" + q
    res = urllib.request.urlopen(url).read().decode('utf-8')
    reres = re.findall('a-size-medium a-link-normal a-text-bold" href="(.*?)"',res)
    url2 = "https://www.boxofficemojo.com" + reres[0]
    res2 = urllib.request.urlopen(url2).read().decode('utf-8')
    regex2 = 'a-section a-spacing-none mojo-performance-summary-table.*?Domestic.*?money">(.*?)<'
    domestic = re.findall(regex2,res2,re.DOTALL)[0]
    regex2 = 'a-section a-spacing-none mojo-performance-summary-table.*?International.*?money">(.*?)<'
    intl = re.findall(regex2,res2,re.DOTALL)[0]
    regex2 = 'a-section a-spacing-none mojo-performance-summary-table.*?Worldwide.*?money">(.*?)<'
    worldwide = re.findall(regex2,res2,re.DOTALL)[0]
    regex2 = 'Domestic Opening.*?money">(.*?)<'
    domopen = re.findall(regex2,res2,re.DOTALL)[0]
    return {"Domestic Opening": domopen, "Domestic": domestic,
            "International": intl, "Worldwide Total": worldwide}

def calc_roce(ticker):
    stock = yf.Ticker(ticker)    
    income = stock.quarterly_income_stmt
    balance = stock.quarterly_balance_sheet
    num_quarters = income.shape[1]
    for offset in range(0, num_quarters - 3):
        ttm_ebit = income.loc['Operating Income'].iloc[offset : offset + 4].sum()
        date_label = balance.columns[offset].strftime('%Y-%m-%d')
        latest_bs = balance.iloc[:, offset]
        total_assets = latest_bs.get("Total Assets", 0)
        current_liabilities = latest_bs.get("Current Liabilities", 0)
        capital_employed = total_assets - current_liabilities
        roce = (ttm_ebit / capital_employed) if capital_employed != 0 else 0
        print(f"TTM ending {date_label}: {roce:.2%}")

def get_sp500_pe():
    df = pd.read_csv('schiller.csv')
    df['Date'] = pd.to_datetime(df['Date'])
    df['YoY'] = df['Earnings E'].pct_change(periods=12) * 100
    df['PE_Ratio'] = df['S&P Comp P'] / df['Earnings E']
    return df[['Date','PE_Ratio']]

def plot_modis_fire(outfile):
    url = "https://firms.modaps.eosdis.nasa.gov/data/active_fire/modis-c6.1/csv"
    f = 'MODIS_C6_1_Global_7d.csv'
    if not os.path.isfile("/tmp/" + f):
        data = urllib.request.urlretrieve(url + "/" + f, "/tmp/" + f)
    THRESHOLD = 400.0
    df = pd.read_csv('/tmp/MODIS_C6_1_Global_7d.csv')
    df = df[df['brightness'] > THRESHOLD]
    df['brightness'] = 1.0 - (df['brightness'] / df['brightness'].max())
    m = folium.Map(location=[0,0], zoom_start=2) 
    folium.TileLayer(tiles="https://{s}.google.com/vt/lyrs=m&x={x}&y={y}&z={z}",
            name='subdomains2',
            attr='attribution',
            subdomains= ['mt0', 'mt1', 'mt2', 'mt3'],
    ).add_to(m)
    for i, row in df.iterrows():
        folium.CircleMarker([row['latitude'],row['longitude']],
                            color='red',
                            radius=2.0).add_to(m)        
    m.save(outfile)

def plot_real_ir_gold(year,outfile='/tmp/out.jpg'):
    gold = get_yahoo_ticker(year, "GC=F")
    cpi = get_fred(year, "CPIAUCSL")
    nominal_ir = get_fred(year, "FEDFUNDS")
    df = cpi.join(gold, how='left')
    df = df.join(nominal_ir, how='left')
    df['inf_yoy'] = df['CPIAUCSL'].pct_change(12) * 100
    df = df.interpolate(method='linear').dropna(axis=0)
    df['real_ir'] = df.FEDFUNDS - df['inf_yoy']
    two_plot(df, "GC=F","real_ir")
    
def yf_pegy(ticker_symbol):
    stock = yf.Ticker(ticker_symbol)
    info = stock.info
    current_price = info.get("currentPrice", info.get("regularMarketPrice", 0))
    pe_ratio = info.get("trailingPE")
    div_yield = info.get("dividendYield")
    eps_growth = info.get("earningsGrowth") * 100
    denominator = eps_growth + div_yield
    print('PEGY:', np.round(pe_ratio / denominator,2))

def comp_bond_yield(ticker):
    url = f"https://www.tradingview.com/symbols/NASDAQ-{ticker}/bonds/"
    response = requests.get(url, impersonate="chrome")
    html_content = response.text

    rows = re.findall(r'<tr[^>]*>.*?</tr>', html_content, re.DOTALL)

    coupon_values = []
    for row in rows:
        # Extract all <td> cells within the row
        cells = re.findall(r'<td[^>]*>(.*?)</td>', row, re.DOTALL)
        # The 4th cell (index 3) is the CurrentCoupon column
        if len(cells) >= 4:
            # Clean HTML tags and trailing '%' sign
            cell_text = re.sub(r'<[^>]+>', '', cells[1]).strip()
            if cell_text.endswith('%'):
                coupon_values.append(cell_text[:-1])
                
    cvals = np.array([float(x) for x in coupon_values])
    return float(np.mean(cvals))

def to_bearing(lat,lon,brng,d):
    R = 6378.1 #Radius of the Earth
    lat1 = math.radians(lat)
    lon1 = math.radians(lon)
    lat2 = math.asin( math.sin(lat1)*math.cos(d/R) +
         math.cos(lat1)*math.sin(d/R)*math.cos(brng))
    lon2 = lon1 + math.atan2(math.sin(brng)*math.sin(d/R)*math.cos(lat1),
                 math.cos(d/R)-math.sin(lat1)*math.sin(lat2))
    lat2 = math.degrees(lat2)
    lon2 = math.degrees(lon2)
    return lat2,lon2

def eq_at(lat,lon,radius,ago,today=datetime.datetime.now(),minmag=5.0):

    lat1,lon1 = to_bearing(lat,lon,np.deg2rad(45),radius)
    lat2,lon2 = to_bearing(lat,lon,np.deg2rad(225),radius)
    minx=np.min((lon1,lon2))
    maxx=np.max((lon1,lon2))
    miny=np.min((lat1,lat2))
    maxy=np.max((lat1,lat2))
    today = datetime.datetime.now()
    start = today - datetime.timedelta(days=ago)

    req = 'https://earthquake.usgs.gov/fdsnws'
    req+='/event/1/query.geojson?starttime=%s&endtime=%s'
    req+='&minlatitude=%d&maxlatitude=%d&minlongitude=%d&maxlongitude=%d'
    req+='&minmagnitude=%f&orderby=time&limit=3000'
    req = req % (start.isoformat(), today.isoformat(),miny,maxy,minx,maxx,minmag)
    qr = requests.get(req).json()
    res = []
    for i in range(len(qr['features'])):
        lat = qr['features'][i]['geometry']['coordinates'][1]
        lon = qr['features'][i]['geometry']['coordinates'][0]
        d = datetime.datetime.fromtimestamp(qr['features'][i]['properties']['time']/1000.0)
        s = float(qr['features'][i]['properties']['mag'])
        sd = d.strftime("%Y-%m-%d %H:%M:%S")
        d = datetime.datetime.fromtimestamp(qr['features'][i]['properties']['time']/1000.0)
        diff = (today-d).days+1
        res.append([sd,s,lat,lon,diff])

    df = pd.DataFrame(res).sort_values(by=0)
    df.columns = ['date','mag','lat','lon','ago']
    df = df.set_index('date')
    res = dict((k + " magnitude:" + str(v['mag']),
                [v['lat'],v['lon']]) for k,v in df.iterrows())    
    return res


if __name__ == "__main__": 
    if sys.argv[1] == "approv":
        trump_approval()
    if sys.argv[1] == "usnavy":
        map_usnavy("usnavy-1117.csv","map06.html")
    if sys.argv[1] == "stats1":
        stats1()
    if sys.argv[1] == "stats2":
        stats2()
    if sys.argv[1] == "schiller":
        schiller_conv()
    if sys.argv[1] == "test":
        res = rottentomatoes("Swordfish")
