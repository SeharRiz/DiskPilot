import streamlit as st

from algorithms import ALGORITHMS
from linux_info import get_disk_info
from plots import plot_comparison, plot_head_movement
from report import report_csv, summary_table

st.set_page_config(page_title='DiskPilot', layout='wide')
st.title('DiskPilot')
st.caption('Disk scheduling simulator and I/O performance analysis')


def parse_requests(text, max_track):
    parts = text.replace(',', ' ').split()
    if not parts:
        raise ValueError('Enter at least one request.')
    try:
        numbers = [int(p) for p in parts]
    except ValueError:
        raise ValueError('Requests must be whole numbers, e.g. 82, 170, 43.')
    bad = [n for n in numbers if n < 0 or n > max_track]
    if bad:
        raise ValueError(f'These tracks are outside 0 to {max_track}: {bad}')
    return numbers


# ---------- Inputs ----------
st.sidebar.header('Inputs')
max_track = int(st.sidebar.number_input('Last track number', min_value=1, value=199, step=1))
head = int(st.sidebar.number_input('Initial head position', min_value=0,
                                   max_value=max_track, value=min(50, max_track), step=1))
req_text = st.sidebar.text_input('Requests (comma separated)', '82, 170, 43, 140, 24, 16, 190')
direction_label = st.sidebar.radio('Direction', ['Towards higher tracks', 'Towards lower tracks'])
direction = 'up' if direction_label == 'Towards higher tracks' else 'down'
algo_name = st.sidebar.selectbox('Algorithm', list(ALGORITHMS.keys()))

try:
    requests = parse_requests(req_text, max_track)
except ValueError as error:
    st.error(str(error))
    st.stop()

results = {name: fn(head, requests, max_track, direction) for name, fn in ALGORITHMS.items()}

tab_sim, tab_compare, tab_linux = st.tabs(['Simulation', 'Comparison', 'Linux disk info'])

with tab_sim:
    result = results[algo_name]
    col1, col2, col3 = st.columns(3)
    col1.metric('Total head movement', result['total'])
    col2.metric('Average seek distance', round(result['total'] / len(requests), 2))
    col3.metric('Requests served', len(result['order']))
    st.write('**Service order:** ' + ' → '.join(str(t) for t in result['order']))
    steps = len(result['path']) - 1
    if steps > 0:
        step = st.slider('Replay head movement (step)', 0, steps, steps)
    else:
        step = 0
    st.pyplot(plot_head_movement(result['path'], max_track,
                                 title=f'{algo_name} head movement', upto=step))

with tab_compare:
    table = summary_table(results, len(requests))
    st.dataframe(table, hide_index=True)
    best_name = table.iloc[0]['Algorithm']
    best_total = table.iloc[0]['Total head movement']
    st.success(f'Lowest head movement: {best_name} ({best_total} tracks)')
    st.pyplot(plot_comparison(results))
    st.download_button('Download report (CSV)', report_csv(table),
                       'diskpilot_report.csv', 'text/csv')

with tab_linux:
    disks = get_disk_info()
    if disks:
        st.dataframe(disks, hide_index=True)
    else:
        st.warning('Could not read disk information. Is lsblk installed?')
