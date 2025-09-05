#REMEBER TO ALWAYS DEACTIVATE THE VIRTUAL ENVIRONMENT (PUT: deactivate) source myenv/bin/activate

#uvicorn First.APP.main:app --reload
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
import io
import base64
import re
from nba_api.stats.endpoints import PlayByPlay
from collections import Counter, defaultdict

app = FastAPI()

# Correct the static file directory path
app.mount("/static", StaticFiles(directory="First/APP/static"), name="static")
@app.get("/", response_class=HTMLResponse)
async def homepage():
    html_path = Path("First/APP/static/templates/index.html")  # Corrected path
    if html_path.exists():
        return html_path.read_text(encoding="UTF-8")
    return "<h1>This does not work</h1>"


data = pd.read_excel('/Users/pranavpalani/Library/CloudStorage/OneDrive-UniversityofToronto/Nba Teams.xlsx')
team_data = pd.read_excel('/Users/pranavpalani/Library/CloudStorage/OneDrive-UniversityofToronto/NBA 2023_24.xlsx')
two_three = pd.read_excel('/Users/pranavpalani/Library/CloudStorage/OneDrive-UniversityofToronto/NBA Teams 2023.xlsx')
two_four = pd.read_excel('/Users/pranavpalani/Library/CloudStorage/OneDrive-UniversityofToronto/Nba 24 teams.xlsx')
all_together = pd.read_excel('/Users/pranavpalani/Library/CloudStorage/OneDrive-UniversityofToronto/Draft Picks.xlsx')
all_players = pd.read_excel('/Users/pranavpalani/Library/CloudStorage/OneDrive-UniversityofToronto/2000s NBA Players.xlsx')


def avg_func(stat):
        averages_22_23 = team_data[(team_data['Min'] > 12) & (team_data['GP'] > 20)][stat].mean()
        averages_22_23 = averages_22_23
        return(averages_22_23)

avg_func("PTS")

# filterd_teams = data[(data['WIN%'] > 0.5) & (data['PTS'] > 115)]

filterd_teams = data.sort_values(by='WIN%', ascending=False).head(5)

# print(filterd_teams.head[5])

best_team = filterd_teams.iloc[0]["Team"]
print("The", best_team, "are the best team in the NBA!")


def first_func():
    response = input("Who is your favourite team: ")
    their_team = data[data['Team'] == response]["Team"]

    if not their_team.empty:
        their_team = their_team.iloc[0]
        print(f"You like the {their_team}??")
        tbeir_points = filterd_teams.iloc[0]["PTS"]
        result = f"This is their average points: {tbeir_points}"
        print (result)
    else:
        result = f"Dawg, what is {response}?"
        print(result)

    return result
       

def third_func ():
    user_player = input('Who is your Player? ').lower()
    their_player = team_data[team_data['Player'].str.lower() == user_player]
    
    
    if not their_player.empty:
        x = 0
        bad_stat = ""
        player_name = their_player.iloc[0]['Player']
        player_min = their_player.iloc[0]['Min']
        stats = ['GP', 'Min', 'PTS', 'AST', 'REB']
        print(f"These are the stats for your {player_name}")

    for stat in stats:
        the_stat = their_player.iloc[0][stat]
        print(f"{stat}: {the_stat}")

    print(f"Now, These are the per 1 minute stats for {player_name}")
    
    for stat in stats:
        the_stat = their_player.iloc[0][stat]
        per_one = (the_stat/player_min)*12
        print(f"This is {player_name}'s {stat}s per minute: {per_one}")

        if per_one < 10:
            x = x +1
            bad_stat = (f"{bad_stat} {stat},")

    if x > 2:
        print(f"{player_name} is ass")
        print(f"{bad_stat}")
    else:
        print(f"{player_name} isn't THAT bad")
        print(f"{bad_stat}")
    
    print("THe for loop is done")


def fifth_func():
    user_player = input('Who is your Player?\n').lower()
    their_player = team_data[team_data['Player'].str.lower() == user_player]
    if not their_player.empty:
        return(their_player)
    else:
        return None

def fourth_func():
    results = fifth_func()
    player_name = results.iloc[0]['Player']
    print(f"This is the result: {player_name}")
    player_points = team_data.loc[team_data['Player'] == player_name, 'PTS'].values[0]

    percentile = round(percentileofscore(team_data['PTS'], player_points))
    print(f"{player_name} is pretty good, they're in the {percentile} percentile of Points Scored!")




def sixth_func(player_name = "", test_index = True):
    
    if player_name == "":
        results = fifth_func()
        player_name = results.iloc[0]['Player']
        print(f'\n{player_name}:')

    stats = ["PTS", "AST", "REB", "STL", "BLK", "FG%", "3P%", "GP", "Min"]
    above_avg = ""
    the_percentile = ""
    total = 0 

    if player_name not in team_data['Player'].values:
        print(f"Player {player_name} not found in the dataset.")
        return 

    for stat in stats:
        player_stat = team_data.loc[team_data['Player'] == player_name, stat].values[0]
        percentile = round(percentileofscore(team_data[stat], player_stat))
        if test_index == True:
            print(f"{stat}s Percentile: {percentile}")
        else:
            the_percentile += f"{stat}s Percentile: {percentile}"
        total = total + percentile
        if percentile > 50:
            above_avg = (f"{above_avg}{stat},")

    total = f'{player_name} average percentile is: {total/9}\n'
    above_avg = f"{player_name} is also above average in these stats:\n{above_avg}\n"
    if test_index == True:
        print(total)
        print(above_avg)
    else:
        together = total + above_avg + the_percentile
        return(together)

def seventh_func(test_index = True):
    results = fifth_func()
    player_name = results.iloc[0]['Player']
    message = ""
    message += f"Player Profile for {player_name}\nHeight: {results.iloc[0]['Height']}\nWeight: {results.iloc[0]['Weight']}"
    message += f"\n{player_name} was picked {results.iloc[0]['DRAFT NUMBER']} in the {results.iloc[0]['DRAFT YEAR']} draft!"
    message += f"\n{player_name} Stats for the 23-24 NBA Season"

    stats = ["PTS", "AST", "REB", "BLK", "STL"]
    for stat in stats:
        message = message+ f"{stat}s: {results.iloc[0][stat]}"
    print("\n")
    results = sixth_func(player_name, False)
    if test_index == True:
        print(message)
    else:
        results += results + message 
        return results
    
def eighth_func(test_function = True, their_player = ""):
    if test_function == True:
        results = fifth_func()
        if results.empty:
            return "<p>No player found!</p>"
    else:
        results = their_player
    player_name = results.iloc[0]['Player']
    height = results.iloc[0]['Height']
    weight = results.iloc[0]['Weight']
    draft_number = results.iloc[0]['DRAFT NUMBER']
    draft_year = results.iloc[0]['DRAFT YEAR']

    # Create HTML profile string
    profile = f"""
    <div style="font-family: Arial, sans-serif; color: #333; padding: 20px;">
        <h2>Player Profile for {player_name}</h2>
        <p class="Footer"><strong>Height:</strong> {height}</p>
        <p class="Function"><strong>Weight:</strong> {weight}</p>
        <p class="Function"><strong>Drafted:</strong> {draft_number} in the {draft_year} draft</p>
    </div>
    """
    return profile

#  total = f'{player_name} average percentile is: {total/9}\n' & f"{player_name} is also above average in these stats:\n{above_avg}\n"

def tenth_func(results,test_index = True):
    if test_index == True:
        results = fifth_func()
        user_player = results.iloc[0]['Player']
        their_player = team_data[team_data['Player'].str.lower() == user_player.lower()]
    else:
        results = results
        user_player = results.iloc[0]['Player']
        their_player = team_data[team_data['Player'].str.lower() == user_player.lower()]
    
    if user_player:
        if not results.empty:
            player_team = their_player.iloc[0]['Team']
            stats = ("PTS","OREB", "AST", "STL","BLK", "TOV", "FG%", "3P%")
            mvp_stat = two_four[two_four['Team'].str.lower() == player_team.lower()]  
            mvp_stat = mvp_stat.iloc[0]['Team']  
            total_contributed = 0
            for stat in stats:
               
                if stat not in ["FG%", "3P%"]:
                    contributed = (team_data.loc[team_data['Player'] == user_player, "GP"].values[0]/82) * (team_data.loc[team_data['Player'] == user_player, stat].values[0]/ two_four.loc[two_four['Team'] == mvp_stat, stat].values[0])
                    contributed = round(contributed * 100)
                elif stat == "FG%" or (stat == "3P%" and their_player.iloc[0]['3PM'] > 0.5):
                    contributed = (team_data.loc[team_data['Player'] == user_player, "GP"].values[0]/82) * ((team_data.loc[team_data['Player'] == user_player, stat].values[0]/100) * team_data.loc[team_data['Player'] == user_player, "PTS"].values[0])
                else:
                    contributed = 0
                new_contributed = ((contributed * (team_data.loc[team_data['Player'] == user_player, stat].values[0]) + avg_func(stat)))

                if stat not in ["TOV"]:
                    total_contributed += new_contributed
                else:
                    total_contributed -= (team_data.loc[team_data['Player'] == user_player, stat].values[0]) + avg_func(stat)
            
            total_contributed = (total_contributed/8)
            total_contributed = (total_contributed/10)
            if total_contributed <0:
                total_contributed = round(total_contributed * -1)
            return(round(total_contributed))

def elevnth_func(user_player, test_index = True):
    if test_index == True:
        user_player = input('Who is your Player?\n').lower()
        their_player = all_together[all_together['Player'].str.lower() == user_player.lower()]
        total_potential = 0
    else:
        their_player = all_together[all_together['Player'].str.lower() == user_player.lower()]
        total_potential = 0
    
    x = 0
    if not their_player.empty:
        their_player_sorted = their_player.sort_values(by='YEAR')
        
        # Get the row corresponding to the highest year
        row_with_max_year = their_player_sorted.loc[their_player_sorted['YEAR'].idxmax()]
        
        # Get the index of the row with the highest year
        idx_max_year = their_player_sorted['YEAR'].idxmax()
        
        # Get the row before the max year (if it exists)
        row_before = their_player_sorted.iloc[their_player_sorted.index.get_loc(idx_max_year) - 1] if their_player_sorted.index.get_loc(idx_max_year) > 0 else None
        
        if row_before is None:
            return None
    stats = ("Min", "PTS", "FG%", "3P%", "REB", "AST", "STL","BLK")
    for stat in stats:
        #FIX THIS PART NEXT, make it so...
        potential =  round(row_with_max_year[stat]/row_before[stat], 1)
        
        if stat == "BLK":
            potential = potential + 0.7
        if stat == "STL":
            potential = potential + 0.7
        if potential < 0: 
            x += + 1
        total_potential += potential    
    
    total_potential = total_potential/8
    total_potential = total_potential * 100
    total_potential = total_potential - 100
    total_potential = round(total_potential, 1)
    total_potential = f'{total_potential}%'
    return(total_potential)
#FIX THIS SO IT WORKS OUT THE BY QUARTER STATS

def twelfth_func():
    user_player = input('Who is your Player?\n').lower()
    their_player = all_together[all_together['Player'].str.lower() == user_player.lower()]
    their_player_sorted = their_player.sort_values(by='YEAR').iloc[:, :27]
    row_with_max_year = their_player_sorted.loc[their_player_sorted['YEAR'].idxmax()]
    max_year = their_player_sorted['YEAR'].max()
    row_with_height = row_with_max_year["Height"]

    their_year = all_together[all_together['YEAR'] == max_year]
    other_heights = their_year[their_year['Height'] == row_with_height]
    other_heights = other_heights.iloc[ :, :27]
    stats = ["PTS", "AST", "REB", "STL", "BLK", "FG%", "3P%", "GP", "Min"]
    message = ""
    the_percentile = ""
    total = 0
    above_avg = ""
    below_avg = ""
    print(f"THIS is their 3P%: {row_with_max_year['3P%']}")

    for stat in stats:
        
        valid_stats = other_heights[stat].dropna()
                
        player_stat = row_with_max_year[stat]  # Access the player's stat from the row directly
        percentile = round(percentileofscore(valid_stats, player_stat))
        the_percentile += f"{stat}s Percentile: {percentile}%\n"
        total += percentile
        
        if percentile > 50:
            above_avg += f"{stat}, "
        else:
            below_avg += f"{stat}, "
            message += f"{stat}s: {player_stat}\n"
    print(the_percentile)
    print(message)

#Draft function
def thirteenth_func():
    user_player = input('Who is your Player?\n').lower()
    their_player = all_together[all_together['Player'].str.lower() == user_player.lower()]
    their_player_sorted = their_player.sort_values(by='YEAR').iloc[:, :27]
    row_with_max_year = their_player_sorted.loc[their_player_sorted['YEAR'].idxmax()]

    their_pick = all_together[all_together['DRAFT NUMBER'] == row_with_max_year['DRAFT NUMBER']]
    their_pick = their_pick[their_pick['Age'] == row_with_max_year['Age']]
    their_pick = their_pick.iloc[ :, :27]
    stats = ["PTS", "AST", "REB", "STL", "BLK", "FG%", "3P%", "GP", "Min"]
    the_percentile = ""
    total = 0

    for stat in stats:
        valid_stats = their_pick[stat].dropna()
                
        player_stat = row_with_max_year[stat]  # Access the player's stat from the row directly
        percentile = round(percentileofscore(valid_stats, player_stat))
        the_percentile += f"{stat}s Percentile: {percentile}%\n"
        total += percentile
    print(the_percentile)
    
# vert_plot("Otto Porter Jr.")

# WAS WORTH THE MONEY FUNCTION: + Other players who deserve to be paid as much as them
def func_14():
    results = fifth_func()
    user_player = results.iloc[0]['Player']
    total_worth = 0
    if user_player:
        if not results.empty:
            player_team = results.iloc[0]['Team']
            stats = ("PTS", "REB", "AST", "STL","BLK", "TOV", "FG%", "3P%")
            team_stat = two_four[two_four['Team'].str.lower() == player_team.lower()]   
            total_contributed = 0
            for stat in stats:
                if stat not in ["FG%", "3P%"]:
                    contributed = (results.iloc[0]['GP']/82) * (results.iloc[0][stat]/team_stat.iloc[0][stat])
                    contributed = contributed * 100
                elif stat == "FG%" or (stat == "3P%" and results.iloc[0]['3PM'] > 0.5):
                    contributed = (results.iloc[0]['GP']/82) * ((results.iloc[0][stat]/100) * results.iloc[0]['PTS'])                    
                else:
                    contributed = 0
                
                if stat not in ["TOV"]:
                    total_contributed += contributed
                else:
                    total_contributed -= contributed 
            
            total_contributed = total_contributed/7
            #THIS IS FOR THE 23-24 NBA SEASON SALARY CAP
            player_worth = (136021000*(total_contributed/100))
            formatted_salary_one = f"{player_worth:,.0f}"
            print(f"THIS IS HOW MUCH {user_player} SHOULD BE PAID ${formatted_salary_one}")
    
            for stat in stats:
                player_stat = results.iloc[0][stat]
                average_stat = avg_func(stat)
                
                if player_stat > average_stat:
                    if stat == "TOV":
                        player_worth = player_worth * 0.9
                    else:
                        player_worth = player_worth * 1.1
                else:
                    if stat == "TOV":
                        player_worth = player_worth * 1.1
                    else:
                        player_worth = player_worth * 0.9  

            total_worth = player_worth
            formatted_salary_two = f"{total_worth:,.0f}"
            print(f"THIS IS HOW MUCH {user_player} SHOULD BE PAID ${formatted_salary_two}")
            the_percentile = ""

            total = 0
            # ALSO, if they are in the top 10% Do X1.5
            for stat in stats:
                player_stat = results.iloc[0][stat]
                percentile = round(percentileofscore(team_data[stat], player_stat))
                the_percentile += f" {stat}s Percentile: {percentile}%\n"
                if stat not in ["TOV"]:
                    if percentile > 89 and percentile <95:
                        player_worth = player_worth * 1.05
                    elif percentile > 95:
                        player_worth = player_worth * 1.1
                    elif percentile > 80 and percentile <89:
                        player_worth = player_worth * 1.25
                    elif percentile < 80:
                        player_worth = player_worth * 0.975
                
            total_worth = player_worth
            formatted_salary = f"{total_worth:,.0f}"
            print(f"THIS IS HOW MUCH {user_player} SHOULD BE PAID ${formatted_salary}")
            print(the_percentile)
#FIX BROLYN

from nba_api.stats.endpoints import playercareerstats, commonplayerinfo
from nba_api.stats.static import players


def player_history():
    # Search for the player
    user_player = input('Who is your Player?: ').lower()
    all_teams = []
    the_teams = []
    x = -1
    player = players.find_players_by_full_name(user_player)[0]

    # Fetch player ID
    player_id = player['id']

    # Get player career stats (includes season-by-season details)
    career_stats = playercareerstats.PlayerCareerStats(player_id=player_id)

    # Extract team history dataframe
    team_history = career_stats.get_data_frames()[0]
    player = players.find_players_by_full_name(user_player)

    if player:
        player_id = player[0]['id']
        
        player_info = commonplayerinfo.CommonPlayerInfo(player_id=player_id)
        player_data = player_info.get_normalized_dict()
        team_played = team_history['TEAM_ABBREVIATION']
        college = player_data['CommonPlayerInfo'][0]['SCHOOL']
        message = f"{college}"
    
    for index, team in enumerate(team_played):
        all_teams.append(team)
        x += 1
        if index > 0 and all_teams[index] == all_teams[index - 1]:
            y = 1
        else:
            the_teams.append(team)
            print(f"He First played with {team} during the {team_history['SEASON_ID'][x]} season")
            message += f" → {team}"

    print(message)


import requests
from PIL import Image
from io import BytesIO

def player_pic(user_player):
    player = players.find_players_by_full_name(user_player)
    if not player:
        return None  # Return None if the player is not found
    
    player_id = player[0]['id']
    image_url = f"https://cdn.nba.com/headshots/nba/latest/1040x760/{player_id}.png"
    return image_url  # Just return the URL


from bs4 import BeautifulSoup


#ADD the SHOT/STEALS/BLOCK CHART
def get_player_id(player_name):
    player = players.find_players_by_full_name(player_name)
    return player[0]['id'] if player else None

def fetch_shot_data(player_name, season):
    player_id = get_player_id(player_name)
    if not player_id:
        return f"Player '{player_name}' not found."

    try:
        shotchart = shotchartdetail.ShotChartDetail(
            team_id=0,
            player_id=player_id,
            season_type_all_star='Regular Season',
            season_nullable=season
        )
        shot_data = shotchart.get_data_frames()[0]
    except Exception as e:
        return f"Error fetching shot data: {e}"
    return shot_data

width = 600
height = 1128 / 2
key_height = 228
inner_key_width = 144
outer_key_width = 192
backboard_width = 72
backboard_offset = 48
neck_length = 6
hoop_radius = 9
hoop_center_y = backboard_offset + neck_length + hoop_radius
three_point_radius = 285
three_point_side_radius = 264
three_point_side_height = 168

# Court themes
court_themes = {
    "light": {
        "court": "floralwhite",
        "lines": "#999999",
        "text": "#222222",
        "made": "#00bfc4",
        "missed": "#f8766d",
        "hex_border_size": 1,
        "hex_border_color": "#000000",
    },
    "dark": {
        "court": "#000004",
        "lines": "#999999",
        "text": "#f0f0f0",
        "made": "#00bfc4",
        "missed": "#f8766d",
        "hex_border_size": 0,
        "hex_border_color": "#000000",
    },
    "ppt": {
        "court": "gray20",
        "lines": "white",
        "text": "#f0f0f0",
        "made": "#00bfc4",
        "missed": "#f8766d",
        "hex_border_size": 0,
        "hex_border_color": "gray20",
    },
}

# Function to create circle points
def circle_points(center, radius, num_points=100):
    theta = np.linspace(0, 2 * np.pi, num_points)
    x = center[0] + radius * np.cos(theta)
    y = center[1] + radius * np.sin(theta)
    return np.column_stack((x, y))

def vert_plot_two (user_player, season):
    theme = court_themes["light"]

    # Set default values
    three_point_radius = 285
    three_point_side_height = 168
    
    # Court elements
    perimeter = [[-width / 2, 0], [width / 2, 0], [width / 2, height], [-width / 2, height], [-width / 2, 0]]
    outer_key = [[-outer_key_width / 2, 0], [outer_key_width / 2, 0], [outer_key_width / 2, key_height], [-outer_key_width / 2, key_height], [-outer_key_width / 2, 0]]
    backboard = [[-backboard_width / 2, backboard_offset], [backboard_width / 2, backboard_offset]]
    neck = [[0, backboard_offset], [0, backboard_offset + neck_length]]
    hoop = circle_points(center=(0, hoop_center_y), radius=hoop_radius)
    restricted_area = circle_points(center=(0, hoop_center_y), radius=4)

    # Three-point line (straight + arc) I'M GUESSING THIS IS THE FAULT
    straight_x_left = [three_point_side_radius, three_point_side_radius]
    straight_y_left = [0, three_point_side_height]
    straight_x_right = [-three_point_side_radius, -three_point_side_radius]
    straight_y_right = [0, three_point_side_height]

    arc_angle = np.linspace(
        np.arcsin(three_point_side_height / three_point_radius),
        np.pi - np.arcsin(three_point_side_height / three_point_radius),
        100,
    )
    arc_x = three_point_radius * np.cos(arc_angle)
    arc_y = hoop_center_y + three_point_radius * np.sin(arc_angle)

    # Combine straight lines and arc
    # Ensure left arc is connected to the left straight line and right arc to the right straight line
    three_point_line_x = np.concatenate([straight_x_left, arc_x, straight_x_right[::-1]])  # Reverse right side
    three_point_line_y = np.concatenate([straight_y_left, arc_y, straight_y_right[::-1]])  

    player_name = f"{user_player}"
    shot_data = fetch_shot_data(player_name, season)

    a = []
    b = []

    if isinstance(shot_data, pd.DataFrame):
        for z in range(min(155, len(shot_data))):
            a.append(shot_data['LOC_X'][z])  # Adjust for your shot_func logic if necessary
            b.append(shot_data['LOC_Y'][z])  # Adjust for your shot_func logic if necessary

    shot_a = []
    shot_b = []

    for i in range(len(a)):  # Loop over the indices
        # Convert from inches to feet and adjust for orientation
        if a[i] < -200:
            shot_a.append(a[i] - 48)  # Adjust the logic if necessary
        elif a[i] > 200:
            shot_a.append(a[i] + 48)
        elif b[i]> 175 and a[i] < -165:
            shot_a.append(a[i] - 48 )
        elif b[i]> 165 and a[i] > 150:
            shot_a.append(a[i] + 48)
        else:
            shot_a.append(a[i])

        if b[i] > 202:
            shot_b.append(b[i] + hoop_center_y + 48)
        else:
            shot_b.append(b[i] + hoop_center_y)

    plt.figure(figsize=(10, 5))
    plt.scatter(shot_a, shot_b, color='Green', label='Shot Location', zorder=5)
    plt.plot(*zip(*perimeter), color=theme["lines"])
    plt.plot(*zip(*outer_key), color=theme["lines"])
    plt.plot(*zip(*backboard), color=theme["lines"])
    plt.plot(*zip(*neck), color=theme["lines"])
    plt.plot(hoop[:, 0], hoop[:, 1], color=theme["lines"])
    plt.plot(restricted_area[:, 0], restricted_area[:, 1], color=theme["lines"])
    plt.plot(three_point_line_x, three_point_line_y, color=theme["lines"])

    plt.scatter(shot_a, shot_b, color='Green', label='Point (10, 10)', zorder=10)
    # Styling
    plt.gca().set_facecolor(theme["court"])
    plt.axis("equal")
    plt.xlim([-width / 2, width / 2])
    plt.ylim([0, height])
    plt.xlabel("X-Length (feet)")
    plt.ylabel("Y-Length (feet)")
    plt.title("Basketball Court")
    #Save the figure to a buffer
    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)
    plt.close()
    # Encode the image as a base64 string
    image_base64 = base64.b64encode(buf.read()).decode('utf-8')
    buf.close()
    return f"data:image/png;base64,{image_base64}"

#THIS IS THE MOST IMPORTANT FUNCTION
# Set up Jinja2 template environment

template_env = Environment(
    loader=FileSystemLoader("First/APP/static/templates"),
    autoescape=True
)

@app.get("/players", response_class=HTMLResponse)
async def get_player(request: Request):
    # Get the query parameter 'query' from the URL
    user_player = request.query_params.get('query', '').lower()
    
    # Assuming team_data is defined and filtered
    if user_player:
        their_player = all_players[all_players['Player'].str.lower() == user_player]
        if not their_player.empty:
            player_name = their_player.iloc[0]['Player']
            height = their_player.iloc[0]['Height']
            weight = their_player.iloc[0]['Weight']
            draft_number = their_player.iloc[0]['DRAFT NUMBER']
            draft_year = their_player.iloc[0]['DRAFT YEAR']
            above_avg = ""
            total = 0 
            all_stats = pd.DataFrame()
            
            last_year_stats = their_player.loc[their_player['YEAR'].idxmax()]
            last_year = last_year_stats['YEAR']
            if their_player.empty:
                return
            player_name = their_player.iloc[0]['Player']
            exact_player = their_player[their_player['YEAR'] == last_year]
            if exact_player.empty:
                return
            their_year = all_players[all_players['YEAR'] == last_year]
            stats = ["PTS", "AST", "REB", "STL", "BLK", "FG%", "3P%", "GP", "Min"]
            below_avg = ""
            the_percentile = ""
            message = ""
            for stat in stats:
                player_stat = exact_player.iloc[0][stat]
                percentile = round(percentileofscore(their_year[stat], player_stat))
                the_percentile += f" {stat}s Percentile: {percentile}%<br>"
                if percentile < 50:
                    below_avg = (f"{below_avg}{stat}, ")
                    message += f"{stat}s: {their_player.iloc[0][stat]}<br>"
                else:
                    above_avg = ((f"{above_avg}{stat}, "))
                    message += f"{stat}s: {their_player.iloc[0][stat]}<br>"
            
            player_profile = player_pic(user_player)
            total = round(total/9)
            above_avg = above_avg
            together = the_percentile
            message = message
            mvp_stat = tenth_func(their_player, False)
            potential = elevnth_func(user_player, False)
            shot_chart = vert_plot_two(player_name, last_year)

            their_player_all = all_together[all_together['Player'].str.lower() == user_player]
            if not their_player_all.empty:
                their_player_sorted = their_player_all.sort_values(by='YEAR').iloc[:, :27]
                for _, row in their_player_sorted.iterrows():
                    all_stats = pd.concat([all_stats, row.to_frame().T], ignore_index=True)
            else:
                return HTMLResponse(content="Player not found in 'all_together'.", status_code=404)

        else:
            return HTMLResponse(content="Player not found.", status_code=404)
    else:
        return HTMLResponse(content="Player query missing.", status_code=400)

    template = template_env.get_template("player.html")  # Don't include the full path  # Convert to string before passing to get_template
    html_content = template.render(
        request=request, 
        player_name=player_name,
        player_profile = player_profile,
        height=height,
        weight=weight,
        draft_number=draft_number,
        draft_year=draft_year,

        avg_percentile=total,
        above_avg=above_avg,
        below_avg=below_avg,
        percentile=together,

        current_stats=message,
        mvp_stat=mvp_stat,
        potential=potential,

        all_stats=all_stats.to_html(index=False),

        shot_chart=shot_chart
)
    return HTMLResponse(content=html_content)


def percentile_func_two():
    user_player = input('Who is your Player?: ').lower()
    year = int(input('Which year?: '))
    their_player = all_players[all_players['Player'].str.lower() == user_player]
    if their_player.empty:
        print(f"I DON'T KNOW {user_player}")
        return
    player_name = their_player.iloc[0]['Player']
    exact_player = their_player[their_player['YEAR'] == year]
    if exact_player.empty:
        print(f"{player_name} did not play during {year}")
        return
    their_year = all_players[all_players['YEAR'] == year]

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


def lastyear_func():
    user_player = input('Who is your Player?: ').lower()
    their_player = all_players[all_players['Player'].str.lower() == user_player]
    last_year_stats = their_player.loc[their_player['YEAR'].idxmax()]
    last_year = last_year_stats['YEAR']
    if their_player.empty:
        print(f"I DON'T KNOW {user_player}")
        return
    player_name = their_player.iloc[0]['Player']
    exact_player = their_player[their_player['YEAR'] == last_year]
    if exact_player.empty:
        print(f"{player_name} did not play during {last_year}")
        return
    their_year = all_players[all_players['YEAR'] == last_year]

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
