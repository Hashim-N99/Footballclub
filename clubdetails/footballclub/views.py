
import requests
from django.shortcuts import render

API_KEY = "123"
BASE_URL = f"https://www.thesportsdb.com/api/v1/json/{API_KEY}"


def get_api_data(endpoint, params=None):
    try:
        response = requests.get(
            f"{BASE_URL}/{endpoint}",
            params=params,
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        return {}


def home(request):
    club_name = request.GET.get("club", "").strip()

    team = None
    players = []
    standings = []
    recent_matches = []
    upcoming_matches = []

    trophies = []

    if club_name:
        data = get_api_data(
            "searchteams.php",
            {"t": club_name}
        )

        teams = data.get("teams") or []

        if teams:
            team = teams[0]
            team_id = team.get("idTeam")
            league_id = team.get("idLeague")

            # 2. Get players
            if team_id:
                player_data = get_api_data(
                    "lookup_all_players.php",
                    {"id": team_id}
                )
                players = player_data.get("player") or []

                # 3. Recent matches
                match_data = get_api_data(
                    "eventslast.php",
                    {"id": team_id}
                )
                recent_matches = match_data.get("results") or []

                # 4. Upcoming matches
                next_data = get_api_data(
                    "eventsnext.php",
                    {"id": team_id}
                )
                upcoming_matches = next_data.get("events") or []

            # 5. League standings
            if league_id:
                table_data = get_api_data(
                    "lookuptable.php",
                    {"l": league_id}
                )
                standings = table_data.get("table") or []

    context = {
        "club_name": club_name,
        "team": team,
        "players": players,
        "standings": standings,
        "recent_matches": recent_matches,
        "upcoming_matches": upcoming_matches,
        "trophies": trophies,
    }

    return render(request, "home.html", context)

#hai