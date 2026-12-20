
class Solution {
    public List<Integer> grayCode(int n) {
        ArrayList<Integer> answer = new ArrayList<>();
        answer.add(0);
        int i = 1;
        while (i < (1 << n)) {
            for (int j = answer.size() - 1; j >= 0; j--) {
                answer.add(answer.get(j) | i);
            }
            i = i << 1;
        }
        return answer;
    }
}
