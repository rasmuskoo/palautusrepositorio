class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.player1_score += 1
        else:
            self.player2_score += 1

    def get_score(self):
        score = ""
        temp_score = 0

        if self.player1_score == self.player2_score:
            score = self._tied_score()
        elif self.player1_score >= 4 or self.player2_score >= 4:
            score = self._endgame_score()
        else:
            score = self._normal_score()

        return score

    def _tied_score(self):
        if self.player1_score == 0:
            return "Love-All"
        if self.player1_score == 1:
            return "Fifteen-All"
        if self.player1_score == 2:
            return "Thirty-All"
        return "Deuce"

    def _endgame_score(self):
        point_difference = self.player1_score - self.player2_score

        if point_difference == 1:
            return "Advantage player1"
        if point_difference == -1:
            return "Advantage player2"
        if point_difference >= 2:
            return "Win for player1"
        return "Win for player2"

    def _normal_score(self):
        return self._score_name(self.player1_score) + "-" + self._score_name(self.player2_score)

    def _score_name(self, points):
        if points == 0:
            return "Love"
        if points == 1:
            return "Fifteen"
        if points == 2:
            return "Thirty"
        return "Forty"
