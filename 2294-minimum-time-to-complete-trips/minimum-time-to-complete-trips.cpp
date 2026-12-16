
class Solution {
public:
    long long minimumTime(vector<int>& time, int totalTrips) {
        long long start = 1;
        long long stop = (long long)*min_element(time.begin(), time.end()) * totalTrips;
        long long m = LLONG_MAX;

        while (start <= stop) {
            long long mid = start + (stop - start) / 2;
            long long s = 0;

            for (int i : time) {
                s += mid / i;
            }

            if (s < totalTrips) {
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
