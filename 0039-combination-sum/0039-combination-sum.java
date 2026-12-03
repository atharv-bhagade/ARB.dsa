class Solution {
    List<List<Integer>> answer = new ArrayList<>();

    public List<List<Integer>> combinationSum(int[] candidates, int target) {

        backtracker(0, 0, new ArrayList<>(), candidates, target);

        return answer;
    }

    void backtracker(int index, int sum, List<Integer> ans,int[] candidates, int target) {

        if (sum == target) {
            answer.add(new ArrayList<>(ans));
            return;
        }
        if (sum > target || index == candidates.length) {
            return;
        }
        ans.add(candidates[index]);
        backtracker(index, sum + candidates[index], ans, candidates, target);
        ans.remove(ans.size() - 1);
        backtracker(index + 1, sum, ans, candidates, target);
    }
}