/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   btree_level_count.c                                :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/16 14:44:08 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/16 15:01:12 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_btree.h"

int btree_level_count(t_btree *root)
{
    int left;
    int right;

    if(!root)
        return 0;
    left = btree_level_count(root->left);
    right = btree_level_count(root->right);
    if (left > right)
        return 1 + left;
    else
        return 1 + right;
}
