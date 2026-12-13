#include <iostream>
#include <vector>
#include <queue>
#include <utility>

using namespace std;

const long long INF = 1e18;

long long dijkstra(const vector<vector<pair<int, int>>>& graph, int start, int end) {
    vector<long long> dist(graph.size(), INF);
    dist[start] = 0;

    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> pq;
    pq.push({0, start});

    while (!pq.empty()) {
        long long cur_dist = pq.top().first;
        int cur_vertex = pq.top().second;
        pq.pop();

        if (cur_vertex == end) {
            return dist[end];
        }
        if (dist[cur_vertex] < cur_dist) {
            continue;
        }

        for (const auto& edge : graph[cur_vertex]) {
            int neighbor = edge.first;
            int weight = edge.second;
            long long d = cur_dist + weight;
            if (d < dist[neighbor]) {
                dist[neighbor] = d;
                pq.push({d, neighbor});
            }
        }
    }
    return -1;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, K;
    if (!(cin >> N >> K)) return 0;

    vector<vector<pair<int, int>>> graph(N + 1);
    for (int i = 0; i < K; ++i) {
        int a, b, l;
        cin >> a >> b >> l;
        graph[a].push_back({b, l});
        graph[b].push_back({a, l});
    }

    int A, B;
    cin >> A >> B;

    cout << dijkstra(graph, A, B) << "\n";
    return 0;
}