
/**
 * Forward declaration of isBadVersion API.
 * bool isBadVersion(int version);
 */

class Solution {
public:
    long long firstBadVersion(long long n) {
        long long start = 1;
        long long stop = n;
        long long m = LLONG_MAX;

        while (start <= stop) {
            long long mid = start + (stop - start) / 2;

            bool r = isBadVersion(mid);

            if (r) {
                stop = mid - 1;
                m = min(m, mid);
            }
            else {
                start = mid + 1;
            }
        }

        return m;
    }
};
