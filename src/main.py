# -*- coding: utf-8 -*-
"""
Created on Sat Feb 24 19:27:45 2023

@author: anubhav.chaturvedi
"""

# Import Libraries and Dependencies
import os
import argparse
import pandas as pd
import numpy as np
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


# Allowed team names in the user input
ALLOWED_TEAM_NAMES = {'CSK', 'DC', 'GT', 'KKR', 'LSG', 'MI', 'PBKS', 'RCB', 'RR', 'SRH'}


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


# Define function to apply exponential weighted average to player points
def apply_ewma(points, alpha=0.2):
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
    points = dict(zip(players, [apply_ewma(literal_eval(points)) for points in player_data['Last5MatchesPoints']]))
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


def extract_teams_data(teams, input_file, output_file):
    """
    Extracts player data for the given teams from an input xlsx file and writes the data to an output CSV file.

    :param teams: A list of two team names to extract data for.
    :param input_file: The input xlsx file to read data from.
    :param output_file: The output CSV file to write the data to.
    """
    # Check if input file exists
    if not os.path.isfile(input_file):
        raise FileNotFoundError(f"File not found: {input_file}")

    # Read all player data from input file
    all_players_data = pd.read_excel(input_file)

    # Filter player data for the given teams
    team1_data = all_players_data[all_players_data['Team'] == teams[0]]
    team2_data = all_players_data[all_players_data['Team'] == teams[1]]

    # Combine data for both teams
    two_teams_data = pd.concat([team1_data, team2_data])

    # Write the combined data to output file
    two_teams_data.to_csv(output_file, index=False)


# Checking if the user input for team names
def check_input_teams(inputTeams):
    """
    This function checks if the input teams are valid and allowed.

    Args:
    teams: A list of two team names.

    Returns:
    True if input condition satisifes.

    Raises:
    ValueError: If the input teams are not valid or allowed.
    """
    if not isinstance(inputTeams[0], str) or not isinstance(inputTeams[1], str):
        raise TypeError("Both team1 and team2 must be strings")
    if not inputTeams[0] or not inputTeams[1]:
        raise ValueError("Both team1 and team2 must not be empty")
    if inputTeams[0] == inputTeams[1]:
        raise ValueError("Team names must be different")
    if inputTeams[0] not in ALLOWED_TEAM_NAMES or inputTeams[1] not in ALLOWED_TEAM_NAMES:
        raise ValueError(f"The team names should be one of the allowed team names: {ALLOWED_TEAM_NAMES}")
    
    return True


# Define main function
def main():
    # Define command line arguments
    parser = argparse.ArgumentParser(description='Generate the best Fantasy Cricket team')
    parser.add_argument('--teams', nargs=2, type=str, required=True, help='Name of the two teams to create the fantasy team from.')
    parser.add_argument('--input_filename', type=str, default='../data/AllPlayersData.xlsx', help='Path of the input file containing the player data for all teams.')
    parser.add_argument('--output_filename', type=str, default='../data/TwoTeamsData.csv', help='Path of the output file to save the filtered player data for two teams.')
    args = parser.parse_args()

    # Converting user input team names into uppercase
    args.teams = [team.upper() for team in args.teams]

    # Check if input team names are valid
    if not check_input_teams(args.teams):
        return

	# Extract data for the given teams
    input_file = args.input_filename
    output_file = args.output_filename
    try:
        extract_teams_data(args.teams, input_file, output_file)
    except ValueError as e:
        print(e)
        return

    # Read player data from CSV file
    player_data_file = output_file
    try:
        player_data = read_player_data(player_data_file)
    except ValueError as e:
        print(e)
        return

    # Create the optimization problem
    prob, players, player_vars = create_problem(player_data, args.teams)

    # Solve the optimization problem
    prob.solve()

    # Print the status of the optimization problem
    print("Status:", LpStatus[prob.status])

    # Print the selected team
    selected_team = []
    for player in players:
        if player_vars[player].value() == 1:
            selected_team.append(player)
    print("Selected team:", selected_team)

    # Update the Selected column in player_data with the selection information
    player_data.loc[player_data['Player'].isin(selected_team), 'Selected'] = 'YES'

    # Print the data of the selected players
    selected_player_data = player_data[player_data["Player"].isin(selected_team)]
    print("\nData of selected players:")
    print(selected_player_data)

    # Print the objective value
    print(f"\nThe expected combined sum of points which the selected team can earn is: {value(prob.objective)}")

# Call the main function
if __name__ == "__main__":
    main()
