# ==========================================
# Streamlit 執行提醒
# 1. 打開專案資料夾 stock-valuation-dashboard
# 2. 在檔案總管上方路徑列輸入：cmd
# 3. 終端機打開後輸入：streamlit run app.py
# ==========================================
# 程式終端開啟
# 1. cd Desktop\stock-valuation-dashboard
# 2. streamlit run app.py
# ==========================================

import streamlit as st

st.title("股票心態馬殺雞")

pe_settings = {
    "大型科技股": [18, 25, 32],
    "AI 伺服器 / 雲端資料中心股": [16, 28, 40],
    "高成長 AI 股": [20, 35, 50],
    "半導體設備股": [18, 28, 38],
    "防禦股": [14, 18, 22],
    "金融股": [9, 12, 15],
    "ETF": [None, None, None]
}

st.subheader("基本資料輸入")

col1, col2 = st.columns(2)

with col1:
    eps = st.number_input("請輸入 EPS", min_value=0.0, step=0.1)

with col2:
    stock_type = st.selectbox(
        "請選擇類股",
        ["大型科技股","AI 伺服器 / 雲端資料中心股", "高成長 AI 股", "半導體設備股", "防禦股", "金融股", "ETF"]
    )

col3, col4 = st.columns(2)

with col3:
    current_price = st.number_input("請輸入目前股價", min_value=0.0, step=1.0)

with col4:
    previous_high = st.number_input("請輸入前高價格", min_value=0.0, step=1.0)

if stock_type != "ETF":
    bear_pe, fair_pe, optimistic_pe = pe_settings[stock_type]

    bear_price = eps * bear_pe
    fair_price = eps * fair_pe
    optimistic_price = eps * optimistic_pe

    pessimistic_price = bear_price
else:
    bear_pe = None
    fair_pe = None
    optimistic_pe = None

    bear_price = None
    fair_price = None
    optimistic_price = None
    pessimistic_price = None


st.subheader("投資目的與決策設定")

col5, col6 = st.columns(2)

with col5:
    investment_goal = st.selectbox(
        "請選擇投資目的",
        ["長期投資", "波段操作", "自訂"]
    )

with col6:
    custom_target_price = 0.0

    if investment_goal == "長期投資":
        target_mode = st.selectbox(
            "請選擇目標價模式",
            ["長期投資，不設定止盈", "參考合理價", "參考樂觀價"]
        )

    elif investment_goal == "波段操作":
        target_mode = st.selectbox(
            "請選擇目標價模式",
            ["獲利 10%", "獲利 30%", "獲利 50%", "回到前高", "自訂目標價"]
        )

    else:
        target_mode = st.selectbox(
            "請選擇目標價模式",
            ["參考合理價", "參考樂觀價", "回到前高", "獲利 10%", "獲利 30%", "獲利 50%", "自訂目標價", "不設定止盈"]
        )


col7, col8 = st.columns(2)

with col7:
    custom_stop_loss_price = 0.0

    if investment_goal == "長期投資":
        stop_loss_mode = st.selectbox(
            "請選擇停損模式",
            ["不使用價格停損，基本面惡化才退出"]
        )

    elif investment_goal == "波段操作":
        stop_loss_mode = st.selectbox(
            "請選擇停損模式",
            ["保守停損 8%", "平衡停損 12%", "積極停損 18%", "自訂停損價"]
        )

    else:
        stop_loss_mode = st.selectbox(
            "請選擇停損模式",
            ["不使用價格停損，基本面惡化才退出", "保守停損 8%", "平衡停損 12%", "積極停損 18%", "自訂停損價"]
        )

with col8:
    confidence_map = {
        1: {"label": "1 分：非常沒信心", "win_rate": 0.35},
        2: {"label": "2 分：偏沒信心", "win_rate": 0.45},
        3: {"label": "3 分：普通，五五波", "win_rate": 0.50},
        4: {"label": "4 分：偏有信心", "win_rate": 0.60},
        5: {"label": "5 分：非常有信心", "win_rate": 0.70},
    }

    confidence_score = st.selectbox(
        "請選擇你的信心等級",
        [1, 2, 3, 4, 5],
        index=2,
        format_func=lambda x: confidence_map[x]["label"]
    )

user_win_rate_decimal = confidence_map[confidence_score]["win_rate"]
st.caption(f"目前信心等級換算勝率：{user_win_rate_decimal * 100:.0f}%")

if target_mode == "自訂目標價" or stop_loss_mode == "自訂停損價":
    col9, col10 = st.columns(2)

    with col9:
        if target_mode == "自訂目標價":
            custom_target_price = st.number_input("請輸入自訂目標價", min_value=0.0, step=1.0)

    with col10:
        if stop_loss_mode == "自訂停損價":
            custom_stop_loss_price = st.number_input("請輸入自訂停損價", min_value=0.0, step=1.0)

st.subheader("投資風格與加碼設定")

col11, col12 = st.columns(2)

with col11:
    investment_style = st.selectbox(
        "請選擇投資風格",
        ["保守型", "平衡型", "積極型"]
    )

with col12:
    add_budget = st.number_input(
        "請輸入預計加碼總金額",
        min_value=0.0,
        step=1000.0
    )


if stock_type != "ETF":
    st.subheader("估值結果")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label=f"悲觀價｜PE {bear_pe}",
            value=f"{bear_price:,.2f}"
        )

    with col2:
        st.metric(
            label=f"合理價｜PE {fair_pe}",
            value=f"{fair_price:,.2f}"
        )

    with col3:
        st.metric(
            label=f"樂觀價｜PE {optimistic_pe}",
            value=f"{optimistic_price:,.2f}"
        )


    if current_price == 0:
        st.info("請輸入目前股價，系統會判斷現價位於哪個估值區間。")
    elif current_price < bear_price:
        st.success("目前股價低於悲觀價，代表價格相對保守。")
    elif current_price < fair_price:
        st.info("目前股價介於悲觀價與合理價之間，屬於相對合理偏便宜區。")
    elif current_price <= optimistic_price:
        st.warning("目前股價介於合理價與樂觀價之間，代表市場已給較高期待。")
    else:
        st.error("目前股價高於樂觀價，代表估值可能偏高，需要小心追高風險。")

else:
    st.info("ETF 暫時不使用 PE 估值，請改用下跌幅度、加碼計畫與資產配置來判斷。")

st.subheader("下跌幅度與回本難度")

if current_price == 0 or previous_high == 0:
    st.info("請輸入目前股價與前高價格，系統會計算下跌幅度與回本需要漲幅。")
elif current_price < previous_high:
    drawdown = (previous_high - current_price) / previous_high
    rebound_needed = (previous_high - current_price) / current_price

    col1, col2 = st.columns(2)

    with col1:
        st.metric("距離前高下跌幅度", f"{drawdown * 100:.2f}%")

    with col2:
        st.metric("回到前高需要漲幅", f"{rebound_needed * 100:.2f}%")

    st.warning("提醒：下跌幅度和回本漲幅不是一樣的。跌得越深，回本需要的漲幅會更大。")
elif current_price == previous_high:
    st.success("目前股價等於前高，沒有下跌，也不需要額外漲幅回本。")
else:
    st.success("目前股價已經高於前高，代表已創新高。")

st.subheader("這次加碼判斷")

target_price = None
stop_loss_price = None

# 目標價模式換算
if target_mode == "長期投資，不設定止盈" or target_mode == "不設定止盈":
    target_price = None
elif target_mode == "參考合理價":
    target_price = fair_price
elif target_mode == "參考樂觀價":
    target_price = optimistic_price
elif target_mode == "回到前高":
    target_price = previous_high
elif target_mode == "獲利 10%":
    target_price = current_price * 1.10
elif target_mode == "獲利 30%":
    target_price = current_price * 1.30
elif target_mode == "獲利 50%":
    target_price = current_price * 1.50
elif target_mode == "自訂目標價":
    target_price = custom_target_price

# 停損模式換算
if stop_loss_mode == "不使用價格停損，基本面惡化才退出":
    stop_loss_price = None
elif stop_loss_mode == "保守停損 8%":
    stop_loss_price = current_price * 0.92
elif stop_loss_mode == "平衡停損 12%":
    stop_loss_price = current_price * 0.88
elif stop_loss_mode == "積極停損 18%":
    stop_loss_price = current_price * 0.82
elif stop_loss_mode == "自訂停損價":
    stop_loss_price = custom_stop_loss_price

# 設定摘要：用一行取代原本多行文字
st.caption(
    f"投資目的：{investment_goal}｜目標價：{target_mode}｜停損：{stop_loss_mode}｜信心：{confidence_map[confidence_score]['label']}"
)

if current_price == 0:
    st.info("請輸入目前股價，系統才可以計算這次加碼是否合理。")

elif target_price is None or stop_loss_price is None:
    if stock_type != "ETF" and bear_price is not None and fair_price is not None:
        if current_price < bear_price:
            st.success(
                "結論：目前股價低於悲觀價，若公司基本面沒有惡化，可視為長期投資的加碼觀察區。"
                "由於你選擇的是不止盈或不使用價格停損模式，因此不套用單次交易期望值模型；"
                "判斷重點應放在估值是否便宜、基本面是否穩定、下跌是否符合分批加碼條件，以及加碼後部位是否過高。"
            )
        elif current_price < fair_price:
            st.info(
                "結論：目前股價低於合理價，屬於長期投資可以觀察的區間。"
                "由於你選擇的是不止盈或不使用價格停損模式，因此不套用單次交易期望值模型；"
                "判斷重點應放在估值是否合理、基本面是否穩定、下跌是否符合分批加碼條件，以及加碼後部位是否過高。"
            )
        else:
            st.warning(
                "結論：目前股價已高於合理價，長期投資仍需注意估值風險與部位比例。"
                "由於你選擇的是不止盈或不使用價格停損模式，因此不建議只因為想加碼就直接投入；"
                "應優先確認基本面是否仍然良好，並避免單一股票部位過高。"
            )
    else:
        st.info(
            "結論：ETF 暫時不使用 PE 估值，也不適合用單次交易期望值模型判斷。"
            "建議改用資產配置、定期定額、下跌分批加碼與總部位比例來決定是否加碼。"
        )

elif target_price <= current_price:
    st.warning("結論：目前目標價沒有高於現價，上漲空間不足，暫時不適合加碼。")

elif stop_loss_price >= current_price:
    st.warning("結論：目前停損價沒有低於現價，風險設定不合理，請重新設定停損價。")

else:
    upside = (target_price - current_price) / current_price
    downside = (current_price - stop_loss_price) / current_price
    break_even_win_rate = downside / (upside + downside)

    expected_value = user_win_rate_decimal * upside - (1 - user_win_rate_decimal) * downside

    # 先給結論
    if expected_value > 0 and user_win_rate_decimal > break_even_win_rate:
        st.success("結論：這次加碼條件合理，可以執行。")
    elif expected_value > 0:
        st.warning("結論：這次加碼勉強可行，但優勢不大，建議降低加碼金額。")
    else:
        st.error("結論：這次加碼不划算，建議不要急著加碼。")

    # 第一排：決策基礎
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("系統目標價", f"{target_price:,.2f}")

    with col2:
        st.metric("系統停損價", f"{stop_loss_price:,.2f}")

    with col3:
        st.metric("你的勝率", f"{user_win_rate_decimal * 100:.0f}%")

    # 第二排：真正影響判斷的核心數字
    col4, col5, col6 = st.columns(3)

    with col4:
        st.metric("上漲空間", f"{upside * 100:.2f}%")

    with col5:
        st.metric("臨界勝率", f"{break_even_win_rate * 100:.2f}%")

    with col6:
        st.metric("期望值", f"{expected_value * 100:.2f}%")

    # 判斷說明收起來，避免主畫面太長
    with st.expander("查看判斷說明"):
        win_rate_gap = user_win_rate_decimal - break_even_win_rate

        st.markdown("### 臨界勝率怎麼看？")

        st.write(
            f"這筆加碼的臨界勝率是 **{break_even_win_rate * 100:.2f}%**。"
        )

        st.write(
            f"意思是：只要你認為這筆操作成功的機率高於 **{break_even_win_rate * 100:.2f}%**，"
            "理論上這筆加碼才比較值得做。"
        )

        if win_rate_gap > 0:
            st.success(
                f"你的勝率是 {user_win_rate_decimal * 100:.2f}%，"
                f"比臨界勝率高出 {win_rate_gap * 100:.2f}%，代表目前勝率條件是有優勢的。"
            )
        elif win_rate_gap == 0:
            st.info(
                "你的勝率剛好等於臨界勝率，代表這筆操作大約是損益兩平，沒有明顯優勢。"
            )
        else:
            st.error(
                f"你的勝率是 {user_win_rate_decimal * 100:.2f}%，"
                f"比臨界勝率低 {abs(win_rate_gap) * 100:.2f}%，代表目前勝率條件不足。"
            )

        st.markdown("### 期望值怎麼看？")

        st.write(
            f"這筆加碼的期望值是 **{expected_value * 100:.2f}%**。"
        )

        if expected_value > 0:
            st.success(
                "期望值大於 0，代表在目前設定的目標價、停損價與勝率假設下，"
                "這筆操作的平均預期結果是正的。"
            )
        elif expected_value == 0:
            st.info(
                "期望值等於 0，代表這筆操作大約是損益兩平，做與不做的差異不大。"
            )
        else:
            st.error(
                "期望值小於 0，代表在目前假設下，這筆操作的平均預期結果偏負，"
                "不建議急著加碼。"
            )

        st.markdown("### 簡單判斷原則")

        st.write("可以加碼的條件：")
        st.write("1. 你的勝率高於臨界勝率")
        st.write("2. 期望值大於 0")
        st.write("3. 上漲空間明顯大於下跌風險")
        st.write("4. 加碼後單一股票部位不會過高")


st.subheader("加碼比例建議")

style_settings = {
    "保守型": {
        "down_ratios": [0.10, 0.15, 0.20, 0.25, 0.30],
        "description": "前期少量投入，保留較多資金等待更低價格。",
        "chase_ratios": [0.40, 0.35, 0.25],
    },
    "平衡型": {
        "down_ratios": [0.20, 0.20, 0.20, 0.20, 0.20],
        "description": "每一批平均投入，適合不想猜低點的分批加碼。",
        "chase_ratios": [0.40, 0.35, 0.25],
    },
    "積極型": {
        "down_ratios": [0.30, 0.25, 0.20, 0.15, 0.10],
        "description": "前期投入較多，適合已經認為價格具吸引力的情況。",
        "chase_ratios": [0.50, 0.30, 0.20],
    },
}

# 從前高下跌的加碼觸發條件
down_trigger_rates = [0.10, 0.15, 0.20, 0.25, 0.30]

# 從目前股價上漲的追價觸發條件
chase_trigger_rates = [0.05, 0.10, 0.15]

selected_style = style_settings[investment_style]
down_ratios = selected_style["down_ratios"]
chase_ratios = selected_style["chase_ratios"]

st.write(f"目前選擇：{investment_style}")
st.write(selected_style["description"])

if add_budget == 0:
    st.info("請輸入預計加碼總金額，系統會計算每一批加碼金額。")

elif current_price == 0:
    st.info("請輸入目前股價，系統才能計算加碼與追價價格。")

else:
    st.write("### 下跌加碼計畫")

    down_trigger_prices = []

    if previous_high == 0:
        st.info("請輸入前高價格，系統才可以計算從高點下跌後的加碼價格。")
    else:
        down_amounts = [
            add_budget * down_ratios[0],
            add_budget * down_ratios[1],
            add_budget * down_ratios[2],
            add_budget * down_ratios[3],
            add_budget * down_ratios[4],
        ]

        down_trigger_prices = [
            previous_high * (1 - down_trigger_rates[0]),
            previous_high * (1 - down_trigger_rates[1]),
            previous_high * (1 - down_trigger_rates[2]),
            previous_high * (1 - down_trigger_rates[3]),
            previous_high * (1 - down_trigger_rates[4]),
        ]

        col1, col2, col3, col4, col5 = st.columns(5)

        with col1:
            st.metric("第 1 批", f"{down_amounts[0]:,.0f}")
            st.caption(f"下跌 {down_trigger_rates[0] * 100:.0f}%")
            st.caption(f"觸發價：{down_trigger_prices[0]:,.2f}")

        with col2:
            st.metric("第 2 批", f"{down_amounts[1]:,.0f}")
            st.caption(f"下跌 {down_trigger_rates[1] * 100:.0f}%")
            st.caption(f"觸發價：{down_trigger_prices[1]:,.2f}")

        with col3:
            st.metric("第 3 批", f"{down_amounts[2]:,.0f}")
            st.caption(f"下跌 {down_trigger_rates[2] * 100:.0f}%")
            st.caption(f"觸發價：{down_trigger_prices[2]:,.2f}")

        with col4:
            st.metric("第 4 批", f"{down_amounts[3]:,.0f}")
            st.caption(f"下跌 {down_trigger_rates[3] * 100:.0f}%")
            st.caption(f"觸發價：{down_trigger_prices[3]:,.2f}")

        with col5:
            st.metric("第 5 批", f"{down_amounts[4]:,.0f}")
            st.caption(f"下跌 {down_trigger_rates[4] * 100:.0f}%")
            st.caption(f"觸發價：{down_trigger_prices[4]:,.2f}")

    st.write("### 上漲追價計畫")

    enable_chase = st.checkbox("啟用上漲追價計畫", value=True)

    chase_budget = 0.0
    chase_trigger_prices = []

    if enable_chase:
        chase_budget = st.number_input(
            "請輸入追價預算",
            min_value=0.0,
            step=1000.0
        )

        if chase_budget == 0:
            st.info("請輸入追價預算，系統會計算上漲突破時的分批追價金額。")
        else:
            chase_amounts = [
                chase_budget * chase_ratios[0],
                chase_budget * chase_ratios[1],
                chase_budget * chase_ratios[2],
            ]

            chase_trigger_prices = [
                current_price * (1 + chase_trigger_rates[0]),
                current_price * (1 + chase_trigger_rates[1]),
                current_price * (1 + chase_trigger_rates[2]),
            ]

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("追價第 1 批", f"{chase_amounts[0]:,.0f}")
                st.caption(f"上漲 {chase_trigger_rates[0] * 100:.0f}%")
                st.caption(f"觸發價：{chase_trigger_prices[0]:,.2f}")

            with col2:
                st.metric("追價第 2 批", f"{chase_amounts[1]:,.0f}")
                st.caption(f"上漲 {chase_trigger_rates[1] * 100:.0f}%")
                st.caption(f"觸發價：{chase_trigger_prices[1]:,.2f}")

            with col3:
                st.metric("追價第 3 批", f"{chase_amounts[2]:,.0f}")
                st.caption(f"上漲 {chase_trigger_rates[2] * 100:.0f}%")
                st.caption(f"觸發價：{chase_trigger_prices[2]:,.2f}")

            st.warning("提醒：追價適合用在突破後確認趨勢，但不建議在估值明顯偏高時過度追高。")

    st.write("### 操作紀錄提醒")

    st.warning(
        """
        建議你完成這次加碼與追價規劃後，先截圖保存目前結果。

        因為本版本是手動輸入版，下一次重新打開網頁時，
        目前股價、前高價格或你的投資假設可能已經改變，
        系統重新計算後的觸發價與加碼金額也可能不同。
        """
    )

st.divider()

st.subheader("臨界勝率與期望值說明")

with st.expander("什麼是臨界勝率？"):
    st.write(
        """
        臨界勝率代表：  
        在目前的上漲空間與下跌風險下，這筆操作至少需要多少成功機率，期望值才不會小於 0。
        """
    )

    st.write("公式：")

    st.code(
        "臨界勝率 = 下跌風險 ÷ (上漲空間 + 下跌風險)"
    )

    st.write(
        """
        舉例來說，如果一筆操作：
        - 上漲空間是 30%
        - 下跌風險是 10%

        那麼：
        """
    )

    st.code(
        """
臨界勝率 = 10% ÷ (30% + 10%)
臨界勝率 = 10% ÷ 40%
臨界勝率 = 25%
        """
    )

    st.write(
        """
        代表只要你認為這筆操作成功機率高於 25%，  
        這筆操作的期望值才會偏向正數。
        """
    )

with st.expander("什麼是期望值？"):
    st.write(
        """
        期望值代表：  
        把成功時可能賺的報酬，和失敗時可能承擔的損失一起考慮後，  
        這筆操作平均來看是否值得做。
        """
    )

    st.write("公式：")

    st.code(
        "期望值 = 勝率 × 上漲空間 - (1 - 勝率) × 下跌風險"
    )

    st.write(
        """
        舉例來說，如果一筆操作：
        - 勝率是 50%
        - 上漲空間是 30%
        - 下跌風險是 10%

        那麼：
        """
    )

    st.code(
        """
期望值 = 50% × 30% - (1 - 50%) × 10%
期望值 = 15% - 5%
期望值 = 10%
        """
    )

    st.write(
        """
        代表這筆操作在假設勝率成立的情況下，  
        期望值是正的。
        """
    )

with st.expander("為什麼長期投資不一定適合用這個模型？"):
    st.write(
        """
        期望值模型比較適合「有明確目標價與停損價」的波段操作。

        但如果是長期投資，例如以財務自由為目標，  
        可能不會因為股價上漲 10%、30% 或 50% 就止盈，  
        也不一定會因為股價下跌就停損。

        長期投資更適合觀察：
        - 公司基本面是否惡化
        - 現價是否低於合理價或悲觀價
        - 是否符合分批加碼條件
        - 單一股票部位是否過高
        """
    )