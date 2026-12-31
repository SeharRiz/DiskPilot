import pandas as pd


def summary_table(results, num_requests):
    '''Table with total movement, average seek distance and service order.'''
    rows = []
    for name, res in results.items():
        average = res['total'] / num_requests if num_requests else 0
        rows.append({
            'Algorithm': name,
            'Total head movement': res['total'],
            'Average seek distance': round(average, 2),
            'Service order': ' → '.join(str(t) for t in res['order']),
        })
    table = pd.DataFrame(rows)
    return table.sort_values('Total head movement').reset_index(drop=True)


def report_csv(table):
    '''Return the table as CSV text, ready for a download button.'''
    return table.to_csv(index=False)
