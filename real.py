import pandas as pd
import random
from scipy.stats import percentileofscore
import django
from django.urls import path, include
from flask import Flask, Request, render_template
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from fastapi import FastAPI, Request
from jinja2 import Environment, FileSystemLoader
from nba_api.stats.endpoints import shotchartdetail
from nba_api.stats.static import players
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from nba_api.stats.endpoints import playercareerstats, commonteamroster
from nba_api.stats.endpoints import PlayByPlay
import pandas as pd
import re
from nba_api.stats.endpoints import teamyearbyyearstats, teamplayerdashboard
from nba_api.stats.static import teams  

name = "Pranav"
age = 19

print(name)
print('I DON:T KNOW WHAT')

if age >50:
    print("YOU OLD")
else:
    print("You YOUNG")

stats = ["Points", "Assits", "Steals"]

for stat in stats:
    print("This is the Stat:", stat)

squares = [x**2 for x in range(5)]
print (squares)


data = pd.read_excel('/Users/pranavpalani/Library/CloudStorage/OneDrive-UniversityofToronto/Nba Teams.xlsx')
team_data = pd.read_excel('/Users/pranavpalani/Library/CloudStorage/OneDrive-UniversityofToronto/NBA 2023_24.xlsx')

# filterd_teams = data[(data['WIN%'] > 0.5) & (data['PTS'] > 115)]

filterd_teams = data.sort_values(by='WIN%', ascending=False).head(5)
top_five = filterd_teams["Team"]

print("These are the best 5 teams in the NBA:", top_five)
# print(filterd_teams.head[5])

best_team = filterd_teams.iloc[0]["Team"]

print("The", best_team, "are the best team in the NBA!")

#ALSO TWO MORE THINGS: 
#ADD the SHOT/STEALS/BLOCK CHART
def get_player_id(player_name):
    player = players.find_players_by_full_name(player_name)
    return player[0]['id'] if player else None

# Step 2: Fetch Shot Data
def fetch_shot_data(player_name, season):
    player_id = get_player_id(player_name)
    if not player_id:
        return f"Player '{player_name}' not found."

    shotchart = shotchartdetail.ShotChartDetail(
        team_id=0,  # Use 0 for all teams; specific team_id if needed
        player_id=player_id,
        season_type_all_star='Regular Season',
        season_nullable=season)

    shot_data = shotchart.get_data_frames()[0]  # Shot details DataFrame
    return shot_data

def shot_func():
    player_name = "Scottie Barnes"
    season = "2022-23"
    shot_data = fetch_shot_data(player_name, season)

    if isinstance(shot_data, pd.DataFrame):
        data = shot_data.iloc[14]
        game_id = data['GAME_ID']
        print(data)
    else:
        print("DOES NOT WORK")
    # Fetch play-by-play data for the game
    pbp = PlayByPlay(game_id).get_data_frames()[0]
    event_id = data['GAME_EVENT_ID']
    # Filter for the specific event ID
    event_data = pbp[pbp['EVENTNUM'] == event_id]

    # Check if an assist was recorded
    assist_player = event_data.values[0]
    
    if not event_data.empty:
        # Extract the assist information from the column (e.g., column 8)
        assist_info = event_data.values[0]
        please_work = assist_info[9]
        match = re.search(r'\((\w+) \d+ AST\)', please_work)
    
    if match:
        assist_player = match.group(1)  # This will give "Siakam"
        print(assist_player)
    else:
        return

shot_func()

# [68.24999966666667, 69.66666633333332]
# [32.25, 23.333333333333332]



def vert_plot ():
    y = [0, 0, 1128, 1128, 0, 564, 564]
    x = [0, 600, 600, 0, 0, 0, 600]
    home_basket_x = 300
    home_basket_y = 78
    away_basket_x = 300
    away_basket_y = 1050
    home_basket_radius = 9

    Athree_corner_x = [600 - 22, 600 - 22]
    Athree_corner_y = [1128, 960]
    Bthree_corner_x = [0 + 22, 0 + 22]
    Bthree_corner_y = [1128, 960]
    Cthree_corner_x = [600 - 22, 600 - 22]
    Cthree_corner_y = [0, 168] 
    Dthree_corner_x = [0 + 22, 0 + 22]
    Dthree_corner_y = [0, 168]  


    radius = 285
    center_left = (300, 0)  # Center of the arc (home basket center)
    theta_start = np.pi  # Starting angle (180 degrees)
    theta_end = 0       # Ending angle (0 degrees)

    center_right = (300,1128)
    theta_one = np.linspace(theta_start, theta_end, 100)
    three_x_right = center_right[0] - radius * np.cos(theta_one)  # Mirror the x-coordinates
    three_y_right = center_right[1] - radius * np.sin(theta_one)  # Flip the y-coordinates

    # Generate the points on the arc
    theta = np.linspace(theta_start, theta_end, 100)
    three_x_left = center_left[0] + radius * np.cos(theta)
    three_y_left = center_left[1] + radius * np.sin(theta)

    player_name = "Otto Porter Jr."
    season = "2022-23"
    shot_data = fetch_shot_data(player_name, season)


    a = []
    b = []

    if isinstance(shot_data, pd.DataFrame):
        for z in range(min(15, len(shot_data))):
            a.append(shot_func(True, False, z))
            b.append(shot_func(False, True, z))
    print(a)
    print(b)


    shot_a = []
    shot_b = []

    for i in range(len(a)):  # Loop over the indices
        # Convert from inches to feet and adjust for orientation
            if a[i] < 0:
                shot_a.append(home_basket_x + a[i])
                shot_b.append(home_basket_y + b[i])
            else:
                shot_a.append(home_basket_x + a[i])
                shot_b.append(home_basket_y + b[i])

    plt.plot(x, y, label='NBA Court', color='Grey', linestyle='-')
    home_basket = plt.Circle((home_basket_x, home_basket_y), home_basket_radius, color='black', fill=False)
    away_basket = plt.Circle((away_basket_x, away_basket_y), home_basket_radius, color='black', fill=False)
    plt.scatter(shot_a, shot_b, color='Green', label='Shot Location')
    plt.plot(Athree_corner_x, Athree_corner_y, color='Black', linestyle='-')
    plt.plot(Bthree_corner_x, Bthree_corner_y, color='Black', linestyle='-')
    plt.plot(Cthree_corner_x, Cthree_corner_y, color='Black', linestyle='-')
    plt.plot(Dthree_corner_x, Dthree_corner_y, color='Black', linestyle='-')
    plt.plot(three_x_left, three_y_left, color='Black', linestyle='-')
    plt.plot(three_x_right, three_y_right, color='Black', linestyle='-')
    plt.gca().add_patch(home_basket)
    plt.gca().add_patch(away_basket)

    plt.axis('equal')

    # Add labels and title
    plt.xlabel('X-Length (feet)')
    plt.ylabel('Y-Length (feet)')
    plt.title('NBA Court with Shot Location')
    # Show the plot
    plt.show()
vert_plot()

# def test_func():
#     # Save the figure to a buffer
#     buf = io.BytesIO()
#     plt.savefig(buf, format="png")
#     buf.seek(0)
#     plt.close()

#     # Encode the image as a base64 string
#     image_base64 = base64.b64encode(buf.read()).decode('utf-8')
#     buf.close()
#     return f"data:image/png;base64,{image_base64}"

def get_player_season_averages():
    # Find player by name
    user_player = input("Who is your Player?: ").lower()
    user_year = input('What year?: ')
    year = [user_year]
    player = players.find_players_by_full_name(user_player)
    if not player:
        print(f"Player {user_player} not found")
        return
    a = players.get_active_players()
    player_id = player[0]['id']
    # Fetch career stats
    career_stats = playercareerstats.PlayerCareerStats(player_id=player_id)
    stats = career_stats.get_data_frames()[0]
    print(stats)
    team_id = None
    # Display averages for each season
    for _, row,  in stats.iterrows():
        GP = row['GP']  # Correct syntax for variable assignment
        if GP > 0:  # To avoid division by zero
            if row['SEASON_ID'] == user_year:
                print(f"\nSeason: {row['SEASON_ID']}")
                print(f"Team: {row['TEAM_ABBREVIATION']}")
                team_id = row['TEAM_ID']
                print(f"Games Played: {GP}")
                print(f"Points Per Game: {round(row['PTS'] / GP, 1)}")
                print(f"Assists Per Game: {round(row['AST'] / GP, 1)}")
                print(f"Rebounds Per Game: {round(row['REB'] / GP, 1)}")
                print(f"Turnovers Per Game: {round(row['TOV'] / GP, 1)}")
        else:
            print(f"Season: {row['SEASON_ID']} - No games played")
    if team_id:
        team_roster = commonteamroster.CommonTeamRoster(team_id=team_id).get_data_frames()[0]
        print("\nFirst 10 players on the team roster:")
        print(team_roster['PLAYER'])



get_player_season_averages()
               

from nba_api.stats.static import players

# Fetch list of active players
active_players = players.get_active_players()
prev_players = players.get_inactive_players()

# Print details for the first active player
print(prev_players[1:10])

#Percentile For a given year

data = pd.read_excel('/Users/pranavpalani/Library/CloudStorage/OneDrive-UniversityofToronto/Nba Teams.xlsx')
team_data = pd.read_excel('/Users/pranavpalani/Library/CloudStorage/OneDrive-UniversityofToronto/NBA 2023_24.xlsx')
two_three = pd.read_excel('/Users/pranavpalani/Library/CloudStorage/OneDrive-UniversityofToronto/NBA Teams 2023.xlsx')
two_four = pd.read_excel('/Users/pranavpalani/Library/CloudStorage/OneDrive-UniversityofToronto/Nba 24 teams.xlsx')
all_together = pd.read_excel('/Users/pranavpalani/Library/CloudStorage/OneDrive-UniversityofToronto/Draft Picks.xlsx')


def percentile_func_two():
    user_player = input('Who is your Player?: ').lower()
    year = int(input('Which year?: '))
    their_player = all_together[all_together['Player'].str.lower() == user_player]
    if their_player.empty:
        print(f"I DON'T KNOW {user_player}")
        return
    player_name = their_player.iloc[0]['Player']
    exact_player = their_player[their_player['YEAR'] == year]
    if exact_player.empty:
        print(f"{player_name} did not play during {year}")
        return
    their_year = all_together[all_together['YEAR'] == year]

    stats = ["PTS", "AST", "REB", "STL", "BLK", "FG%", "3P%", "GP", "Min"]
    below_avg = ""
    the_percentile = ""

    message = ""
    for stat in stats:
        player_stat = exact_player.iloc[0][stat]
        percentile = percentileofscore(their_year[stat], player_stat) 
        the_percentile += f"{stat}'s Percentile: {round(percentile)}\n"
        if percentile < 50:
            below_avg = (f"{below_avg}{stat}, ")
            message += f"{stat}s: {their_player.iloc[0][stat]}<br>"
    print(the_percentile)

percentile_func_two()

#WHEN BACK FINSIH THE EXCEL SHEET
#AND FINISH THE FUNCTION ABOVE
