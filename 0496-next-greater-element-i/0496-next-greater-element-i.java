class Solution {
    public int[] nextGreaterElement(int[] nums1, int[] nums2) {
        Stack<Integer> ms = new Stack<>();
        HashMap<Integer, Integer> answer = new HashMap<>();

        for (int i = nums2.length - 1; i >= 0; i--) {
            while (!ms.isEmpty() && nums2[i] > ms.peek()) {
                ms.pop();
            }

            if (ms.isEmpty()) {
                answer.put(nums2[i], -1);
            } else {
                answer.put(nums2[i], ms.peek());
            }

            ms.push(nums2[i]);
        }

        int[] ans = new int[nums1.length];

        for (int i = 0; i < nums1.length; i++) {
            ans[i] = answer.get(nums1[i]);
        }

        return ans;
    }
}