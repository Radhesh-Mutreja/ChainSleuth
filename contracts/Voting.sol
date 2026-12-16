// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/// @title Voting
/// @notice Simple transparent on-chain voting demonstration; addresses are not verified identities.
contract Voting {
    struct Candidate {
        string name;
        uint256 voteCount;
    }

    address public immutable admin;
    bool public votingOpen = true;
    Candidate[] public candidates;
    mapping(address => bool) public hasVoted;

    event Voted(address indexed voter, uint256 indexed candidateId);
    event VotingClosed();

    constructor(string[] memory names) {
        require(names.length >= 2, "At least two candidates required");
        admin = msg.sender;
        for (uint256 i = 0; i < names.length; i++) {
            require(bytes(names[i]).length > 0, "Candidate name required");
            candidates.push(Candidate(names[i], 0));
        }
    }

    function vote(uint256 candidateId) external {
        require(votingOpen, "Voting closed");
        require(!hasVoted[msg.sender], "Already voted");
        require(candidateId < candidates.length, "Invalid candidate");
        hasVoted[msg.sender] = true;
        candidates[candidateId].voteCount++;
        emit Voted(msg.sender, candidateId);
    }

    function closeVoting() external {
        require(msg.sender == admin, "Only admin");
        require(votingOpen, "Already closed");
        votingOpen = false;
        emit VotingClosed();
    }

    function candidatesCount() external view returns (uint256) {
        return candidates.length;
    }

    function getWinner() external view returns (string memory name, uint256 votes) {
        require(!votingOpen, "Voting still open");
        uint256 winningId;
        for (uint256 i = 1; i < candidates.length; i++) {
            if (candidates[i].voteCount > candidates[winningId].voteCount) {
                winningId = i;
            }
        }
        return (candidates[winningId].name, candidates[winningId].voteCount);
    }
}
