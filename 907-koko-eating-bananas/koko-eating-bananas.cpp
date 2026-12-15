
class Solution {
public:
    int minEatingSpeed(vector<int>& piles, int h) {
        int start = 1;
        long long int m = LLONG_MAX;
        long long int stop = *max_element(piles.begin(), piles.end());

        while (start <= stop) {
            long long int mid = start + (stop - start) / 2;
            long long int s = 0;

            for (long long int i : piles) {
                s += (i + mid - 1) / mid;
            }

            if (s > h) {
                start = mid + 1;
            }
            else {
                m = min(m, mid);
                stop = mid - 1;
            }
        }

        return m;
    }
};
