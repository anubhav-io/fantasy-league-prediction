# Import Libraries and Dependencies
import os
import random
import pandas as pd
import numpy as np
from itertools import combinations
from tqdm import tqdm
from pulp import *
from ast import literal_eval


# Fantasy League Constraints
MAX_PLAYERS = 11
MAX_BATSMEN = 5
MAX_ALLROUNDERS = 3
MAX_BOWLERS = 5
MAX_KEEPERS = 2
MAX_CREDITS = 100
MAX_PLAYER_IN_EACH_TEAM = 7


# Set the number of simulations to run
NUM_SIMULATIONS = 100

# Define function to backtest the optimization problem
def backtest(player_data, num_simulations=NUM_SIMULATIONS):
    """
    Backtests the optimization problem using Monte Carlo simulations.

    Parameters:
    player_data (pandas.DataFrame): A pandas DataFrame containing the player data.
    num_simulations (int): The number of simulations to run.

    Returns:
    results (pandas.DataFrame): A pandas DataFrame containing the simulation results.
    """
    results = pd.DataFrame()

    # Get the list of unique team names from the player data
    teams = set(player_data['Team'])

    # Generate all possible team combinations
    team_combinations = list(combinations(teams, 2))

    # Iterate over each team combination
    for team_combination in tqdm(team_combinations, desc="Running simulations"):
        # Create a new DataFrame containing only the players from the selected teams
        team_player_data = player_data[player_data['Team'].isin(team_combination)]

        # Create a new DataFrame to store the simulation results
        team_results = pd.DataFrame(columns=['Team', 'Total Points', 'Selected Players'])

        # Run the simulations
        for i in range(num_simulations):
            # Create the optimization problem for the selected team combination
            prob, players, player_vars = create_problem(team_player_data, team_combination)

            # Solve the optimization problem
            prob.solve()

            # Extract the selected players
            selected_players = [player for player in players if player_vars[player].value() == 1]

            # Calculate the total points for the selected players
            total_points = sum([apply_ewma(literal_eval(team_player_data[team_player_data['Player'] == player]['Last5MatchesPoints'].values[0]), random.uniform(0.1, 0.3)) for player in selected_players])

            # Add the simulation results to the team_results DataFrame
            team_results.loc[i] = {'Team': ' vs. '.join(team_combination), 'Total Points': total_points, 'Selected Players': ', '.join(selected_players)}

        # Add the team_results DataFrame to the results DataFrame
        results = pd.concat([results, team_results])

    # Group the simulation results by team and calculate the mean and standard deviation of the total points
    summary_results = results.groupby('Team')['Total Points'].agg(['mean', 'std']).reset_index()

    # Join the summary results to the original team_results DataFrame
    results = pd.merge(results, summary_results, on='Team')

    return results


# Define function to apply exponential weighted average to player points
def apply_ewma(points, alpha):
    """
    Applies the exponential weighted moving average (EWMA) algorithm to a list of points with a given alpha value.
    :param points: A list or numpy array of input points.
    :param alpha: The alpha value to use for the EWMA algorithm.
    :return: A numpy array of smoothed values.
    """
    if not isinstance(points, (list, np.ndarray)):
        raise TypeError("points parameter should be a list or numpy array.")
        
    if len(points) == 0:
        return np.array([])

    weights = np.exp(
        np.arange(len(points), 0, -1) * -alpha
    )
    weights /= weights.sum()
    ewma = np.dot(points, weights)
    return ewma


# Define function to create optimization problem
def create_problem(player_data, teams):
    # Define the decision variables
    players = list(player_data['Player'])
    player_vars = LpVariable.dicts("Player", players, lowBound=0, upBound=1, cat=LpInteger)

    # Create the optimization problem
    prob = LpProblem("FantasyCricketIdealTeam", LpMaximize)

    # Define the objective function
    points = dict(zip(players, [apply_ewma(literal_eval(points), random.uniform(0.1, 0.3)) for points in player_data['Last5MatchesPoints']]))
    prob += lpSum([points[i] * player_vars[i] for i in players])

    # Define the constraints
    prob += lpSum([player_vars[i] for i in players]) == MAX_PLAYERS, "MAX_PLAYERS_CONSTRAINT"
    prob += lpSum([player_data.loc[player_data['Player'] == i, 'Credits'].values[0] * player_vars[i] for i in players]) <= MAX_CREDITS, "MAX_CREDITS_CONSTRAINT"
    prob += lpSum([player_vars[i] for i in players if player_data.loc[player_data['Player'] == i, 'Role'].values[0] == 'BAT']) <= MAX_BATSMEN, "MAX_BATSMEN_CONSTRAINT"
    prob += lpSum([player_vars[i] for i in players if player_data.loc[player_data['Player'] == i, 'Role'].values[0] == 'AR']) <= MAX_ALLROUNDERS, "MAX_ALLROUNDERS_CONSTRAINT"
    prob += lpSum([player_vars[i] for i in players if player_data.loc[player_data['Player'] == i, 'Role'].values[0] == 'BOWL']) <= MAX_BOWLERS, "MAX_BOWLERS_CONSTRAINT"
    prob += lpSum([player_vars[i] for i in players if player_data.loc[player_data['Player'] == i, 'Role'].values[0] == 'WK']) <= MAX_KEEPERS, "MAX_KEEPERS_CONSTRAINT"
    prob += lpSum([player_vars[i] for i in players if player_data.loc[player_data['Team'] == teams[0], 'Player'].str.contains(i).any()]) <= MAX_PLAYER_IN_EACH_TEAM, "MAX_PLAYER_TEAM_1_CONSTRAINT"
    prob += lpSum([player_vars[i] for i in players if player_data.loc[player_data['Team'] == teams[1], 'Player'].str.contains(i).any()]) <= MAX_PLAYER_IN_EACH_TEAM, "MAX_PLAYER_TEAM_2_CONSTRAINT"

    # Add column to player_data indicating whether the player was selected or not
    player_data['Selected'] = [player_vars[i].value() for i in players]

    # Exporting the Linear Programming file
    prob.writeLP("../data/Contraints.lp")

    return prob, players, player_vars


# Define function to read player data from CSV file
def read_player_data(filename):
    """
    Reads player data from a CSV file and returns it as a pandas DataFrame.

    Parameters:
    filename (str): The name of the CSV file containing the player data.

    Returns:
    player_data (pandas.DataFrame): A pandas DataFrame containing the player data.

    Raises:
    FileNotFoundError: If the specified file does not exist.
    KeyError: If the mandatory columns ('Player', 'Team', 'Role', 'Credits', 'Last5MatchesPoints') are not present in the file.
    """
    if not os.path.isfile(filename):
        raise FileNotFoundError(f"File not found: {filename}")
    player_data = pd.read_csv(filename)
    mandatory_columns = ["Player", "Team", "Role", "Credits", "Last5MatchesPoints"]
    if not all(column in player_data.columns for column in mandatory_columns):
        raise KeyError(f"Mandatory columns {mandatory_columns} not found in {filename}")
    return player_data


# Read player data from CSV file
player_data = read_player_data('TwoTeamsData.csv')

# Backtest the optimization problem
results = backtest(player_data)

# Display the simulation results
print(results.head())
