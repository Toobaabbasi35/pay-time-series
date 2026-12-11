
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Import the data and set date as index
df = pd.read_csv(
    'fcc-forum-pageviews.csv',
    index_col='date',
    parse_dates=True
)


# Clean the data: remove bottom and top 2.5%
df = df[
    (df['value'] >= df['value'].quantile(0.025)) &
    (df['value'] <= df['value'].quantile(0.975))
]


# 1. Draw the line plot
def draw_line_plot():

    df_line = df.copy()

    fig, ax = plt.subplots(figsize=(16, 6))

    ax.plot(df_line.index, df_line['value'], color='red')

    ax.set_title(
        'Daily freeCodeCamp Forum Page Views 5/2016-12/2019'
    )
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    fig.savefig('line_plot.png')

    return fig


# 2. Draw the bar plot
def draw_bar_plot():

    df_bar = df.copy()

    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month

    df_bar = df_bar.groupby(
        ['year', 'month']
    )['value'].mean().unstack()

    fig = df_bar.plot(
        kind='bar',
        figsize=(12, 6)
    ).figure

    ax = fig.axes[0]

    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months')

    fig.savefig('bar_plot.png')

    return fig


# 3. Draw the box plots
def draw_box_plot():

    df_box = df.copy()

    # Prepare the data
    df_box.reset_index(inplace=True)

    df_box['year'] = df_box['date'].dt.year
    df_box['month'] = df_box['date'].dt.month

    # Create month labels
    df_box['month_name'] = df_box['date'].dt.strftime('%b')

    # Set month order
    month_order = [
        'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
        'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
    ]

    df_box['month_name'] = pd.Categorical(
        df_box['month_name'],
        categories=month_order,
        ordered=True
    )

    # Create two adjacent box plots
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    # Year-wise box plot
    sns.boxplot(
        x='year',
        y='value',
        data=df_box,
        ax=axes[0]
    )

    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    # Month-wise box plot
    sns.boxplot(
        x='month_name',
        y='value',
        data=df_box,
        order=month_order,
        ax=axes[1]
    )

    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    fig.savefig('box_plot.png')

    return fig
