#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;

// Calculation of the distance between the two strings
int levenshteinDistance(const string& s1, const string& s2) {
    int m = s1.length();
    int n = s2.length();

    vector<vector<int>> dp(m + 1, vector<int>(n + 1, 0));

    for (int i = 0; i <= m; ++i) {
        for (int j = 0; j <= n; ++j) {
            if (i == 0)
                dp[i][j] = j;
            else if (j == 0)
                dp[i][j] = i;
            else if (s1[i - 1] == s2[j - 1])
                dp[i][j] = dp[i - 1][j - 1];
            else
                dp[i][j] = 1 + min({dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]});
        }
    }

    return dp[m][n];
}

int main() {
    vector<string> texts;
    while(true)
    {
        string input;
        char answer;
        cout << "Enter a text: ";
        cin >> input;

        // Find the nearest texts
        vector<pair<int, string>> distances;
        for (const auto& text : texts) {
            int distance = levenshteinDistance(input, text);
            distances.push_back(make_pair(distance, text));
        }

        sort(distances.begin(), distances.end());

        cout << "Closest texts: ";
        for (int i = 0; i < min(3, (int)distances.size()); ++i) {
            cout << distances[i].second << " ";
        }
        cout << endl;

        // Save the new word if it is not already in the list
        bool found = false;
        for (const auto& text : texts) {
            if (levenshteinDistance(input, text) == 0) {
                found = true;
                break;
            }
        }
        if (!found) {
            texts.push_back(input);
        }

        cout << "Do you want to continue(y|n)? ";
        cin >> answer;
        if (answer == 'n') break;
        else continue;
    }
    cout << "Goodbye.";
}