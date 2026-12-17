#include <cstddef>
#include <print>
#include <sstream>
#include <string>
#include <vector>
#include <algorithm>

constexpr char input[] = {
    #embed "input.txt" suffix(, '\0')
};

bool check(std::string prefix, std::string str) {
    std::string_view puzzle = str;
    
    while (!puzzle.empty()) {
        for (uint i = 0; i < prefix.length(); i++) {
            if (i >= puzzle.length()) return true;
            else if (prefix[i] == puzzle[i]) continue;
            else if (prefix[i] == '?' && puzzle[i] != '?') { prefix[i] = puzzle[i]; continue; }
            else if (puzzle[i] == '?') continue;
            else if (prefix[i] != puzzle[i]) return false;
        }
        puzzle.remove_prefix(prefix.length()); // its a string view so this is fine?
    }
    
    return true;
}

void run(std::vector<std::string> puzzles) {
    int result = 0;
    for (const auto& puzzle : puzzles) {
        for (uint i = 1; i < puzzle.length() + 1; i++) {
            std::string prefix = puzzle.substr(0, i);
            if (check(prefix, puzzle) == true) {
                result += i;
                break;
            }
        }
    } 
    std::println("{}", result);
}

int main() {
    char delimiter = '\n';
    std::vector<std::string> puzzles;
    std::string temp;
    std::stringstream ss(input);

    while (std::getline(ss, temp, delimiter)) {
        puzzles.push_back(temp);
        temp.clear();
    }

    run(puzzles);

    std::string puzzle;
    ss.clear();
    ss.str(input);
    while(std::getline(ss, temp, delimiter)) {
        puzzle.append(temp);
    }

    run(std::vector<std::string>{puzzle}); 

    return 0;
}