import requests
import folium
import webbrowser
import os

def get_iss_location():

    try:
        response = requests.get("http://api.open-notify.org/iss-now.json")
        response.raise_for_status()  
        data = response.json()
        
        # 緯度と経度を浮動小数点数に変換して返す
        lat = float(data["iss_position"]["latitude"])
        lon = float(data["iss_position"]["longitude"])
        return lat, lon
    except requests.exceptions.RequestException as e:
        print(f"エラー: APIからデータを取得できませんでした。 {e}")
        return None, None

def create_map(lat, lon):


    iss_map = folium.Map(location=[lat, lon], zoom_start=4)

    tooltip_text = f"ISS is here! ({lat:.2f}, {lon:.2f})"
    folium.Marker(
        [lat, lon], 
        popup="<b>International Space Station</b>", 
        tooltip=tooltip_text,
        icon=folium.Icon(color='red', icon='info-sign')
    ).add_to(iss_map)

    folium.CircleMarker(
        location=[lat, lon],
        radius=50,
        color='#d35400',
        fill=True,
        fill_color='#f39c12'
    ).add_to(iss_map)

    # HTMLファイルとして保存
    file_path = "iss_location.html"
    iss_map.save(file_path)
    print(f"地図を '{file_path}' に保存しました。")
    return file_path

if __name__ == "__main__":
    print("国際宇宙ステーション（ISS）の現在位置を取得中...")
    latitude, longitude = get_iss_location()
    
    if latitude is not None and longitude is not None:
        print(f"現在のISSの位置 -> 緯度: {latitude}, 経度: {longitude}")
        map_file = create_map(latitude, longitude)
        
        # 生成した地図をブラウザで自動的に開く
        webbrowser.open(f"file://{os.path.realpath(map_file)}")