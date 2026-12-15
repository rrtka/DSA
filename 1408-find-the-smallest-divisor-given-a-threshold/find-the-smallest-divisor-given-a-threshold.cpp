
class Solution {
public:
    int smallestDivisor(vector<int>& nums, int threshold) {
        long long int start = 1;
        long long int stop = *max_element(nums.begin(), nums.end());
        long long int m = LLONG_MAX;

        while (start <= stop) {
            long long int mid = start + (stop - start) / 2;
            long long int s = 0;

            for (int i : nums) {
                s += (i + mid - 1) / mid;
            }

            if (s > threshold) {
                start = mid + 1;
            }
            else {
                m = min(m, mid);
                stop = mid - 1;
            }
        }

        return (int)m;
    }
};
