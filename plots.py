from matplotlib.figure import Figure


def plot_head_movement(path, max_track, title='Disk head movement', upto=None):
    '''Line graph of the head path. upto = show only the first N steps.'''
    shown = path if upto is None else path[:upto + 1]
    fig = Figure(figsize=(9, 4.5))
    ax = fig.subplots()
    steps = list(range(len(shown)))
    ax.plot(shown, steps, marker='o', color='tab:blue')
    for step, track in zip(steps, shown):
        ax.annotate(str(track), (track, step), textcoords='offset points',
                    xytext=(0, 7), ha='center', fontsize=8)
    ax.set_xlim(-5, max_track + 5)
    ax.set_ylim(len(path) - 0.5, -0.8)  # step 0 at the top
    ax.set_xlabel('Track number')
    ax.set_ylabel('Step')
    ax.set_title(title)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    return fig


def plot_comparison(results):
    '''Bar chart of total head movement for every algorithm.'''
    names = list(results.keys())
    totals = [results[name]['total'] for name in names]
    fig = Figure(figsize=(7, 4))
    ax = fig.subplots()
    bars = ax.bar(names, totals, color='tab:blue')
    ax.bar_label(bars)
    ax.set_ylabel('Total head movement (tracks)')
    ax.set_title('Algorithm comparison')
    fig.tight_layout()
    return fig
