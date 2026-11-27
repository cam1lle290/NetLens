
import streamlit as st
import pandas as pd
from monitor import run_test, summarize

st.set_page_config(
    page_title="NetLens",
    page_icon="📡",
    layout="wide"
)

st.title("📡 NetLens")

st.subheader("TCP & UDP Network Performance Analyzer")

st.write(
    "Measure and compare TCP and UDP "
    "network performance."
)

# Sidebar
st.sidebar.header("Test Configuration")

st.sidebar.write("Host: 127.0.0.1")
st.sidebar.write("TCP Port: 55000")
st.sidebar.write("UDP Port: 55001")

count = st.sidebar.slider(
    "Number of requests",
    min_value=10,
    max_value=100,
    value=20,
    step=10
)

start = st.sidebar.button(
    "Start Network Test",
    type="primary"
)


def format_ms(value):
    if value is None:
        return "N/A"

    return f"{value:.3f} ms"


if start:
    with st.spinner("Running TCP and UDP tests..."):
        tcp_results = run_test("TCP", count)
        udp_results = run_test("UDP", count)

        st.session_state["tcp"] = tcp_results
        st.session_state["udp"] = udp_results


if "tcp" in st.session_state:

    tcp_results = st.session_state["tcp"]
    udp_results = st.session_state["udp"]

    tcp = summarize(tcp_results)
    udp = summarize(udp_results)

    st.header("Performance Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "TCP Average RTT",
        format_ms(tcp["average"])
    )

    col2.metric(
        "UDP Average RTT",
        format_ms(udp["average"])
    )

    col3.metric(
        "TCP Response Loss",
        f'{tcp["loss"]:.1f}%'
    )

    col4.metric(
        "UDP Response Loss",
        f'{udp["loss"]:.1f}%'
    )

    st.divider()

    st.header("RTT Comparison")

    chart_data = pd.DataFrame({
        "TCP": tcp_results,
        "UDP": udp_results
    }, dtype=float)

    chart_data.index = range(
        1, len(tcp_results) + 1
    )

    chart_data.index.name = "Request"

    if chart_data.notna().any().any():
        st.line_chart(chart_data)
    else:
        st.warning("No successful responses.")

    st.divider()

    st.header("Detailed Statistics")

    table = pd.DataFrame({
        "Metric": [
            "Requests",
            "Successful",
            "Failed",
            "Response Loss",
            "Average RTT",
            "Minimum RTT",
            "Maximum RTT",
            "RTT Jitter"
        ],

        "TCP": [
            tcp["sent"],
            tcp["received"],
            tcp["failed"],
            f'{tcp["loss"]:.1f}%',
            format_ms(tcp["average"]),
            format_ms(tcp["minimum"]),
            format_ms(tcp["maximum"]),
            format_ms(tcp["jitter"])
        ],

        "UDP": [
            udp["sent"],
            udp["received"],
            udp["failed"],
            f'{udp["loss"]:.1f}%',
            format_ms(udp["average"]),
            format_ms(udp["minimum"]),
            format_ms(udp["maximum"]),
            format_ms(udp["jitter"])
        ]
    })

    st.table(table.set_index("Metric").astype(str))

    st.download_button(
        "Download Results (CSV)",
        data=chart_data.to_csv(),
        file_name="netlens_results.csv",
        mime="text/csv"
    )

else:
    st.info(
        "Start both servers and click "
        "'Start Network Test' to begin."
    )

st.divider()

st.caption(
    "NetLens | Computer Networks | Assignment No. 4"
)
